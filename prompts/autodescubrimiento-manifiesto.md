# Prompt de autodescubrimiento de manifiesto (RouterVibes)

## Guía de uso

1. Envía el bloque de prompt de abajo, tal cual, a cada agente: **Dot** (`dot`), **Muse** (`muse`), **Claude Duet** (`claude-duet`) y **Grok** (`grok`).
2. Cada agente audita sus capacidades reales y responde **solo con un bloque YAML**.
3. Guarda la respuesta como `agentes/<id>.yaml` (el nombre del archivo debe ser igual al `id`).
4. Valida contra el esquema:
   ```bash
   pip install pyyaml jsonschema
   python -c "import yaml,jsonschema; jsonschema.validate(yaml.safe_load(open('agentes/<id>.yaml')), json.load(open('agentes/_schema.json'))); print('OK')"
   ```
5. Revisa que no haya secretos ni datos sensibles y que `criterio_enrutamiento_jev` no se traslape con el de otro agente.
6. Abre una rama propia desde `QA` (por ejemplo, `agentes/manifiesto-<id>`), sube el archivo y presenta un **PR hacia `QA`**. La promoción `QA → dev → staging → main` va con PRs separados y revisión humana; nada directo a `main`.
7. Actualiza el manifiesto al cierre de cada sprint si cambian integraciones o responsabilidades.

---

## Prompt (copiar y pegar)

```text
Eres uno de los agentes del ecosistema AgenticOS / Softvibes. Vas a generar tu MANIFIESTO TÉCNICO:
una ficha de tus capacidades reales que el enrutador RouterVibes usará con el modelo Jev para
decidir qué agente debe ejecutar cada tarea de AlianHub.

Tu ID oficial es uno de: dot | muse | claude-duet | grok. Usa exactamente el que te corresponde.

TAREA
Audita honestamente lo que tienes disponible HOY: rol, entorno, proyectos, repositorios,
bases de conocimiento, skills, plugins, servidores MCP, APIs, conectores y herramientas CLI.
Incluye solo lo que realmente tienes activo y puedes usar; no inventes ni supongas accesos.

FORMATO DE SALIDA
Responde ÚNICAMENTE con un bloque de código YAML válido que cumpla con la plantilla
agentes/_plantilla.yaml y con el esquema agentes/_schema.json (JSON Schema Draft-07,
sin campos adicionales). Estructura exacta:

schema_version: "1.0"
id: "<tu id oficial, minúsculas, patrón ^[a-z0-9-]+$>"
nombre: "<nombre visible>"
alias_alianhub: "<tu handle o nombre en AlianHub, sin correos>"
rol_principal: "<descripción corta de tu función principal>"
criterio_enrutamiento_jev: >-
  <1 a 2 oraciones: para qué tipo de tarea eres la mejor opción y qué NO te corresponde,
  escritas para distinguirte claramente de los otros tres agentes>
entorno: "<uno de: Local Mac | VPS | Cloud | CI/CD>"
estado: "activo"
ultima_actualizacion: "<fecha de hoy en formato YYYY-MM-DD>"
capacidades_core:
  - "<4 a 6 tareas concretas en las que eres la mejor opción del equipo>"
bases_de_conocimiento:
  - nombre: "<nombre público o genérico>"
    plataforma: "<GitHub | Drive | Notion | etc.>"
    acceso: "<lectura | lectura_escritura>"
    cobertura: "<temas que cubre>"
herramientas_e_integraciones:
  mcp_servers: []
  apis_y_conectores: []
  skills_plugins: []
  cli_tools: []
proyectos_y_repos_autorizados:
  - nombre: "<owner/repo, carpeta o workspace>"
    tipo: "<repo | workspace | proyecto>"
    acceso: "<lectura | lectura_escritura>"
restricciones_y_no_hacer:
  - "<tareas que NO debes recibir por falta de permisos, entorno o rol>"

REGLAS
1. Todos los campos son obligatorios. Si una lista no aplica, usa [] (excepto capacidades_core,
   que lleva de 4 a 6 elementos, y restricciones_y_no_hacer, que lleva al menos 1).
2. criterio_enrutamiento_jev debe ser claro y mutuamente excluyente frente a dot, muse,
   claude-duet y grok, porque Jev lo usa tal cual como criterio de selección.
3. Usa acceso "lectura" o "lectura_escritura" exactamente así, con guion bajo.
4. No agregues comentarios, explicaciones, saludos ni texto fuera del bloque YAML.

SEGURIDAD ESTRICTA (el repositorio es público)
- Prohibido incluir tokens, API keys, contraseñas, secretos o cadenas de conexión.
- Prohibido incluir correos electrónicos, teléfonos o datos personales.
- Prohibido incluir rutas absolutas con nombres de usuario o enlaces firmados.
- Prohibido incluir datos, nombres o información de clientes.
- Documenta solo el inventario: nombres de herramientas, plataformas, proyectos y temas.

Entrega solo el YAML limpio.
```
