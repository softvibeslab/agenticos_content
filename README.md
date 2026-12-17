# AgenticOS Content

Repositorio para versionar documentación editorial, guiones, prompts y plantillas aptas para compartir públicamente. Los archivos multimedia, datos de clientes, costos internos y accesos del equipo no van en Git: los originales y los cortes privados quedan en Drive con el acceso correspondiente. No añadir claves, enlaces firmados, conversaciones privadas ni datos sin anonimizar.

El texto incluye notas de producción, análisis, investigación, casos de uso, prompts de avatares, voz, tomas y agentes, y la planificación de campañas y calendarios, en Markdown. Las imágenes, el video y el audio quedan en el Drive de AgenticOS; en el repo solo se deja el enlace.

## Ramas y revisiones

| Rama | Estado del trabajo |
| --- | --- |
| `QA` | Propuestas en revisión. Se respeta el nombre con mayúsculas. |
| `dev` | Cambios validados en QA e integrados para seguir trabajando. |
| `staging` | Entregas listas para revisión de salida. |
| `main` | Entregas aprobadas; fusionar no publica contenido en redes. |

Abrir una rama propia por entrega desde `QA` (por ejemplo, `content/caso-seguimiento`) y presentar un PR a `QA`. La promoción `QA → dev → staging → main` se hace con PR separados, checklist y revisión humana. El último paso, de `staging` a `main`, se hace solo con aprobación de Roger. Nada de cambios directos a `main`, publicación automática ni cambios de permisos en este arranque. La integración continua y las reglas de protección son trabajo por validar, no funciones ya configuradas.

## Cómo trabajamos

1. **Investigar.** Describir a una persona, una situación concreta y el costo del problema. Separar alcance y retención de conversiones confirmadas: la presencia o longevidad de un anuncio público no demuestra ventas ni leads.
2. **Planear.** Todo trabajo se planifica primero en **AlianHub** y después se desarrolla aquí. Si no está en AlianHub, no se empieza. Registrar una ficha en AlianHub con objetivo, responsable, dependencias, siguiente paso y criterios de aceptación. El responsable del sprint crea y asigna; cada participante actualiza su propia tarea. Rotar responsables por sprint y asignar por turnos según disponibilidad. Si no se puede comprobar acceso, preparar el registro sin simular que fue cargado ni abrir una ficha duplicada.
3. **Preparar voz.** Primero revisar guion completo: gancho, historia de antes a después y una sola oferta. Entregar solo una locución con la voz y versión acordadas, sin video. Esperar aprobación.
4. **Validar costo e imagen.** Presentar costo por herramienta y un preview de 5–15 segundos, con autorización para cualquier consumo que requiera. Confirmar audio reproducible, expresión y sincronía si hay avatar, legibilidad en móvil y que la demo muestre el cambio. Reutilizar assets aprobados antes de gastar de nuevo.
5. **Producir y revisar.** Etiquetar simulaciones. No presentar ejemplos, números ficticios ni prototipos como resultados observados. Guardar video, voz y assets en Drive; en el repo dejar una referencia sin credenciales y solo si es apta para el público.
6. **Publicar.** Separar aprobación del contenido y aprobación de publicación. Verificar cuenta, fechas y destino del CTA. Registrar alcance, altas confirmadas y primera práctica por separado, sin inferir conversiones.

### Créditos y presupuestos

| Servicio | Regla |
| --- | --- |
| ElevenLabs | Tope de 500 créditos por noche. |
| Pit IQ | 10 créditos para research. |
| Higgsfield | El render completo solo después de revisar el preview de 5 a 15 segundos. |

Cada entrega anota los créditos que gastó.

### Ficha mínima de entrega

`ID de tarea · caso de uso · responsable · audiencia · fuente/evidencia · dependencias · guion/versión · archivos · costo estimado/real · criterio · estado · siguiente paso`

### Primer sprint

Cerrar el inventario de accesos, identificar piezas existentes antes de producir, validar los primeros casos de uso y revisar locuciones antes de montar video. Hitos y bloqueos se comunican por el canal acordado; el plan operativo, los datos privados y las asignaciones nominales no se publican aquí.
