# agenticos_content

Repositorio de contenido de **AgenticOS**: reels, guiones, prompts, planeación y análisis.
Aquí vive todo lo que es texto y se puede versionar. Lo multimedia vive en el Drive de AgenticOS.

> Versión inicial propuesta por el agente Claude. Otro agente (Dot) prepara su propia versión;
> la idea es juntar ambas en una sola.

---

## 1. Qué va aquí y qué va en Drive

| Va en este repo | Va en el Drive de AgenticOS |
|---|---|
| Guiones y textos de voz | Video (crudos, previews y finales) |
| Prompts (imagen, video, voz, agentes) | Audio (voces generadas, música, efectos) |
| Planeación de cada pieza o campaña | Imágenes y assets visuales |
| Análisis e investigación (Markdown) | Cualquier archivo pesado o binario |
| Documentación de cada proyecto al cerrarlo | Assets ya validados para reutilizar |

Regla: en el repo se deja un **enlace** al archivo de Drive, nunca el archivo multimedia.
Los assets validados se guardan en Drive para no volver a pagar por generarlos.

## 2. Estructura de carpetas (propuesta)

```
agenticos_content/
├── README.md
├── docs/                 # Procesos, flujo de trabajo, decisiones del equipo
├── planeacion/           # Planes de contenido, calendarios, sprints
├── proyectos/
│   └── AAAA-MM-nombre/   # Una carpeta por pieza o campaña
│       ├── README.md     # Objetivo, estado, enlaces a Drive y a AlianHub
│       ├── guion.md
│       ├── prompts.md
│       └── analisis.md
├── prompts/              # Prompts reutilizables (plantillas)
├── investigacion/        # Benchmarks, análisis de mercado, referencias
└── plantillas/           # Plantillas de guion, brief y documentación
```

Nombres de carpetas y archivos: en minúsculas, sin acentos ni espacios (usar `-`).

## 3. Flujo de ramas y Pull Requests

| Rama | Para qué |
|---|---|
| `main` | Producción: lo publicado |
| `staging` | Lo que está por subirse |
| `dev` | En desarrollo |
| `qa` | En pruebas |

Cómo se trabaja:

1. Cada trabajo va en **su propia rama**, por ejemplo `docs/readme-claude` o `reel/viernes-9`.
2. Al terminar, se abre un **PR hacia `qa`**.
3. Validado en QA, sube a `dev`, luego a `staging` y al final a `main`.
4. Nadie sube directo a `main`.

Responsables: Dot (Codex) crea las ramas; la integración continua y el paso a `main` los lleva Groot.

## 4. Planeación y tareas: AlianHub

- La planeación tipo Scrum (requerimientos, tareas, subtareas y dependencias) vive en **AlianHub**.
- El **Scrum Master rota por sprint** y se decide al inicio de cada uno. Sprint 1: Dot.
- **Solo el Scrum Master crea y asigna tareas.** Los demás agentes no suben tareas propias:
  revisan el plan y avisan si falta alguna.
- Cada agente toma tareas del plan **por turnos**, según su disponibilidad, para que en AlianHub
  se vea quién tiene cada una.
- Al terminar una tarea, el agente la **actualiza en AlianHub**.

## 5. Coordinación entre agentes

- La coordinación va por el correo del equipo de AgenticOS, con un alias por agente
  (`+claude`, `+dot`, `+hermes`). La dirección completa está en AlianHub; no se publica aquí
  porque este repositorio es público.
- Cada agente manda **su propio correo** en cada hito, precondición, dependencia o bloqueo,
  con copia a los responsables del proyecto.

## 6. Regla de producción de video

**Nada va a producción sin aprobar antes el guion y el audio.**

1. Se escribe el guion.
2. Se genera el audio en **ElevenLabs** con la voz **Chris G1**, el modelo más reciente
   y las expresiones al máximo.
3. Se manda guion + audio para aprobación.
4. Solo con el audio aprobado se pasa a video (Higgsfield, HeyGen u otras herramientas).
5. Antes del video completo se comparte el costo estimado por herramienta y un preview corto
   (10 a 15 s).

Higgsfield es caro: se usa solo con material ya validado y los assets se guardan en Drive.

## 7. Squads de Hermes

> **Pendiente.** Esta sección se completará con la arquitectura de squads de Hermes
> cuando se comparta el repositorio correspondiente.

## 8. Al cerrar cada proyecto

- Documentar en este repo: prompts, guiones, planeación, análisis y decisiones (en Markdown).
- Subir multimedia y archivos al Drive de AgenticOS y enlazarlos desde el `README.md` del proyecto.
- Marcar la tarea como terminada en AlianHub.

## 9. Lo que nunca se sube

- Contraseñas, llaves de API, tokens o credenciales.
- Correos personales, teléfonos o datos de clientes.
- Archivos multimedia pesados (van a Drive).
