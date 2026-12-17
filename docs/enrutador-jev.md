# Enrutador de tareas con Jev — RouterVibes (AlianHub ↔ GitHub)

> Asignación automática de requerimientos, tareas y subtareas de **AlianHub** hacia los agentes del ecosistema (**Dot, Muse, Claude Duet, Grok**), usando **Jev 1.16** como motor de decisión y `softvibeslab/agenticos_content` como fuente única de verdad de capacidades.

**Estado:** Fase 1 (estándar de manifiestos). IDs oficiales: `dot`, `muse`, `claude-duet`, `grok`.

---

## 1. Arquitectura híbrida aprobada

El **motor RouterVibes** vive 24/7 en el **VPS** como microservicio ligero, con doble entrada:

1. **Herramientas MCP** (para Hermes, Dot, Muse, Claude Duet, Grok u otros orquestadores, dentro o fuera de Hermes):
   - `enrutar_tarea`: recibe la tarea y devuelve la decisión de Jev, el manifiesto ganador y un prompt base de asignación.
   - `listar_manifiestos`: devuelve los manifiestos vigentes cargados y el commit SHA consultado.
   - `refrescar_cache`: fuerza la recarga de manifiestos desde GitHub.
2. **Endpoint HTTP** para webhooks:
   - `POST /webhooks/alianhub`: nueva tarea o subtarea en AlianHub.
   - `POST /webhooks/github`: `push` a `main` que toque `agentes/`, para invalidar la caché.

El agente **RouterVibes en Grok Bot** actúa como arquitecto y mantenedor: esquema, prompts, calibración de umbrales y coordinación de PRs.

```text
[AlianHub: nueva tarea/subtarea] ──webhook HTTP──┐
                                                ▼
[Orquestadores vía MCP] ──enrutar_tarea──────► [RouterVibes en VPS]
                                                  1. Lee manifiestos de softvibeslab/agenticos_content @ main (caché)
                                                  2. Filtra estado: "activo" y valida contra agentes/_schema.json
                                                  3. Jev 1.16 · Llamada 1: agente + categoría + complejidad
                                                  4. Jev 1.16 · Llamada 2: factibilidad de herramientas (Noul) del ganador
                                                  5. Aplica umbrales y genera el prompt de asignación
                                                │
                                                ▼
                                   [JSON de decisión + manifiesto ganador + prompt]
                                                │
                                                ▼
                          [Hermes / Scrum Master asigna en AlianHub + comentario de trazabilidad]
```

### Principios de diseño

1. **Fuente única de verdad:** solo se leen los manifiestos fusionados en `main` dentro de `agentes/`.
2. **Salida tipada:** Jev no redacta texto; devuelve elecciones (`Choice`), puntajes (`Score`) y probabilidades (`Noul`) consumibles por código. El prompt de asignación lo arma el servicio con plantilla.
3. **Respeto al flujo Scrum:** el enrutador asiste al Scrum Master de turno; nunca reemplaza su criterio en casos dudosos.
4. **Seguridad por diseño:** el repo es público; ningún manifiesto lleva credenciales ni datos sensibles.

---

## 2. Estructura de carpetas

```text
agenticos_content/
├── README.md
├── agentes/
│   ├── _plantilla.yaml       # Plantilla estándar de referencia
│   ├── _schema.json         # JSON Schema (Draft-07) de validación
│   ├── dot.yaml             # Manifiesto de Dot
│   ├── muse.yaml            # Manifiesto de Muse
│   ├── claude-duet.yaml     # Manifiesto de Claude Duet
│   └── grok.yaml            # Manifiesto de Grok
├── docs/
│   └── enrutador-jev.md     # Este documento
└── prompts/
    └── autodescubrimiento-manifiesto.md   # Prompt para que cada agente genere su manifiesto
```

El nombre del archivo debe coincidir con el campo `id` (`agentes/<id>.yaml`). Los archivos que empiezan con `_` son de soporte y el enrutador los ignora.

### Campos clave del manifiesto

| Campo | Uso en el enrutador |
| --- | --- |
| `id` | Opción del `Choice` de Jev y mapeo a AlianHub. |
| `alias_alianhub` | Usuario/agente real en AlianHub al que se asigna. |
| `criterio_enrutamiento_jev` | Texto del `criteria` de ese agente en el `Choice`. |
| `estado` | Solo `activo` participa; `mantenimiento` y `saturado` se excluyen. |
| `capacidades_core`, `herramientas_e_integraciones`, `proyectos_y_repos_autorizados`, `bases_de_conocimiento` | Contexto que Jev compara contra la tarea. |
| `restricciones_y_no_hacer` | Límites que descartan al agente. |

---

## 3. Integración con Jev 1.16

- **Endpoint:** `POST /v1/systemone` (TypeSafe API u OpenRouter).
- **Autenticación:** API key en variable de entorno del VPS; nunca en el repo ni en logs.
- Jev evalúa **todas las preguntas de un mismo request en paralelo** sobre el mismo `state`. Por eso la verificación de herramientas no puede preguntar por "el agente elegido" en la misma llamada: todavía no se conoce el resultado. Se usan **2 llamadas encadenadas** (milisegundos en total).

### State block (ambas llamadas)

- **Tarea:** `titulo`, `descripcion`, `tipo` (requerimiento/tarea/subtarea), `etiquetas`, `dependencias`.
- **Agentes:** manifiestos activos compilados (sin campos internos innecesarios).

### Llamada 1 — selección

| Pregunta | Tipo | Opciones / escala |
| --- | --- | --- |
| `agente_asignado` | `Choice` | `dot`, `muse`, `claude-duet`, `grok` (IDs de manifiestos activos) + `requiere_humano` |
| `categoria_tarea` | `Choice` | `codigo_y_git`, `contenido_y_guion`, `integracion_y_datos`, `qa_y_deploy`, `planeacion` |
| `complejidad` | `Score` | 1 a 5 |

- El `criteria` de cada agente se arma **directamente desde `criterio_enrutamiento_jev`** de su manifiesto. Deben ser **mutuamente excluyentes**: si dos criterios se traslapan, Jev reparte probabilidad y baja la confianza.
- `requiere_humano`: "La tarea es ambigua, requiere decisión de negocio, aprobación de Roger o no encaja claramente con ningún agente activo."
- Instrucción: *"Analizando el objetivo de la tarea y comparándolo contra capacidades_core, herramientas_e_integraciones, proyectos_y_repos_autorizados y restricciones_y_no_hacer de los manifiestos activos, ¿qué agente debe ejecutar esta tarea?"*

### Llamada 2 — factibilidad

Solo si la Llamada 1 devolvió un agente (no `requiere_humano`).

| Pregunta | Tipo | Afirmación |
| --- | --- | --- |
| `tiene_herramientas_necesarias` | `Noul` | *"El agente **<id ganador>** cuenta explícitamente en su manifiesto con las integraciones, MCPs, bases de conocimiento y permisos de lectura/escritura necesarios para completar esta tarea sin bloqueos."* |

Se nombra explícitamente al ganador y se incluye su manifiesto completo en el `state`.

---

## 4. Reglas de umbral

| Condición | Acción |
| --- | --- |
| `confianza >= 0.80` **y** `noul >= 0.70` | Asignar (o sugerir) al agente en AlianHub y generar el prompt de asignación. |
| `noul < 0.70` | Etiquetar `bloqueada-permisos` y avisar al Scrum Master del sprint activo. |
| `confianza < 0.80` o resultado `requiere_humano` | Triaje manual por el Scrum Master del sprint activo. |
| Error de Jev, GitHub o manifiesto inválido | No asignar; mandar a triaje manual con el motivo. |

La regla de permisos (`noul`) se evalúa antes que la de confianza cuando ambas fallan, para que el bloqueo quede visible.

Los umbrales son iniciales y se calibran en la Fase 2 con 15–20 tareas reales de AlianHub.

---

## 5. Salida y prompt de asignación

`enrutar_tarea` regresa, por ejemplo:

```json
{
  "agente_asignado": "claude-duet",
  "confianza": 0.91,
  "noul_herramientas": 0.86,
  "categoria_tarea": "codigo_y_git",
  "complejidad": 3,
  "decision": "asignar",
  "manifiestos_commit_sha": "<sha de main>",
  "manifiesto_ganador": { "id": "claude-duet", "...": "..." },
  "prompt_asignacion": "..."
}
```

El `prompt_asignacion` es una plantilla estructurada (objetivo, alcance, criterios de aceptación, herramientas relevantes del manifiesto, restricciones) que Hermes o el Scrum Master enriquecen antes de asignar en AlianHub.

---

## 6. Caché de manifiestos

- TTL de **5 a 10 minutos** leyendo `main`.
- Invalidación inmediata por webhook de GitHub (`push` a `main` con cambios en `agentes/`) o con `refrescar_cache`.
- Cada manifiesto se valida contra `agentes/_schema.json`; uno inválido se excluye y se reporta, sin tumbar el servicio.
- Se guarda el **commit SHA** de `main` consultado para trazabilidad.

---

## 7. Trazabilidad en AlianHub

Cada asignación deja un comentario automático con:

- Agente asignado y confianza de Jev (`Choice`).
- Resultado de verificación de herramientas (`OK` o `Advertencia de permisos`, con el valor `Noul`).
- Categoría y complejidad.
- Commit SHA de los manifiestos consultados.
- Decisión final: asignada, `bloqueada-permisos` o triaje manual.

---

## 8. Mantenimiento

- **Cada agente** mantiene su propio `agentes/<id>.yaml` usando `prompts/autodescubrimiento-manifiesto.md`, con PR desde rama propia hacia `QA` y promoción `QA → dev → staging → main`.
- **Cierre de sprint:** si un agente recibió nuevas integraciones o cambió de responsabilidades, el Scrum Master pide actualizar su manifiesto.
- Cambios a `_plantilla.yaml` o `_schema.json` suben `schema_version` y se avisan a todos los agentes.

---

## 9. Seguridad (repo público)

Prohibido en cualquier manifiesto, doc o prompt:

- Tokens, API keys, contraseñas, secretos o cadenas de conexión.
- Correos privados, teléfonos o datos personales.
- Rutas absolutas con nombres de usuario o del equipo.
- Enlaces firmados, IDs internos sensibles o datos de clientes.

Solo se documenta el **inventario** de capacidades: nombres de herramientas, plataformas y temas.
