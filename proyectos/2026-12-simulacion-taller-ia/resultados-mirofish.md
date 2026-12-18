# Taller de AgenticOS · Escenario C: embajadores

**Mantendría el 14 de enero si la campaña debe cerrar ese día.** La comparación de fechas viene del modelo de difusión, no de OASIS. Esta corrida sirve para detectar fricciones en la invitación, pero no para fijar un aforo ni elegir embajadores: las respuestas variaron mucho según la posición del perfil en cada grupo.

## Qué ocurrió en la simulación local C01

De 100 lectores sintéticos expuestos una vez, **80 indicaron que se registrarían**: 46 preveían asistir y 34 no. Los otros 20 no se registrarían. Son decisiones generadas antes del evento, no inscripciones, conexiones a Zoom ni ventas comprobadas.

Se verificaron 118 perfiles distintos, 18 publicaciones iniciales con los autores y textos previstos, 80 comentarios y 20 silencios. Las 118 altas de OASIS corresponden a cuentas de la plataforma. Los 80 comentarios no equivalen a los 80 registros simulados: una persona comentó sin registrarse y otra se registraría sin comentar.

- **Mensajes:** Kevin Duarte tuvo 6 intenciones de registro entre 6 exposiciones y 3 de asistencia. Gaby Poot tuvo 5 de 5 para ambas decisiones. Son ejemplos para volver a probar, no una clasificación de desempeño. Cada invitación recibió solo 5 o 6 exposiciones asignadas.
- **Objeciones:** el comentario 6 cuestiona la utilidad de la IA para su trabajo; el 30 menciona exceso de trabajo. Los comentarios 33, 34 y 41 repiten la misma falta de tiempo. La disponibilidad ya variaba entre los perfiles. Probaría una invitación que enseñe un ejemplo del oficio, indique duración y horario, y permita guardar la cita.
- **Control de calidad:** solo hubo 37 textos distintos entre los 80 comentarios. En 16 de 20 rondas el primer lector no se registraría; en 16 de 20 el tercero preveía asistir. También apareció una decisión de asistencia acompañada por un «no puedo». La repetición y el patrón por posición impiden interpretar los resultados como demanda de mercado.

## Qué fecha conviene comparar

Medianas de asistentes del modelo de difusión, con y sin kit de materiales. El kit supone mayor activación, frecuencia y respuesta; su ventaja se introdujo en el modelo, no se midió en una campaña.[1][3]

| Fecha | Base | Con kit |
|---|---:|---:|
| 22 dic 2026 | 11,3 | 27,5 |
| 5 ene 2027 | 15,7 | 36,7 |
| 12 ene | 27,1 | 66,3 |
| 14 ene | 27,8 | 67,3 |
| 19 ene | 28,8 | 70,0 |
| 21 ene | 29,3 | 71,3 |
| 26 ene | 30,3 | 72,7 |

El 14 lidera dentro del plazo. En todo el calendario gana el 26, fuera de la ventana. Los intervalos centrales del modelo base se solapan: del 13,5 al 45,9 para el 14 y del 15,2 al 49,0 para el 26. No aplazaría el taller solo por esa diferencia. El 14, el modelo base proyecta 59,2 registros y 27,8 asistentes frente a 142,3 y 67,3 con kit. A diferencia de C01, simula el alcance, por lo que no comparte el denominador de 100 lectores.[1][3]

La simulación anterior del taller privado encontró 6 afiliados seguros y 6 posibles entre 18, y apuntó a las posadas como distracción.[2] Aquí los 18 publicaron por diseño. Para planificar, separaría la decisión de compartir de la reacción de quien recibe el mensaje.

## Método y siguiente prueba

Adaptación local del motor OASIS de MiroFish, sin grafo de Zep ni publicaciones reales. Se usó un solo entorno tipo Reddit, no algoritmos de distribución independientes para cada red. Se asignó a cada lector uno de seis nichos y un mensaje; se incluyó el último comentario disponible del hilo. Qwen3 4B local generó cinco decisiones juntas por ronda y el controlador ejecutó las acciones en OASIS. Las 20 rondas espaciadas 36 horas cubrieron del 16 de diciembre al 13 de enero, antes del evento del 14. No se simularon entradas al evento. Gasto incremental de API: USD 0.

La revisión cruzó las decisiones de C01 con autores, publicaciones y comentarios en SQLite. Se conservaron los insumos privados fuera del repositorio. No se ejecutó A: antes de ampliar la prueba conviene corregir el sesgo por posición. Repetiría C con una consulta por lector, rotación aleatoria de mensajes dentro de cada nicho y varias semillas. Compararía la invitación actual con una demostración concreta, registrando por separado exposición, intención y asistencia comprobada en una futura prueba real.

## Sources

[1] https://github.com/softvibeslab/agenticos_content/blob/ecbc919c0b0c73bad22db7cafe06939ddc184ade/proyectos/2026-12-simulacion-taller-ia/modelo/resultados-difusion.json — modelo/resultados-difusion.json
[2] https://github.com/softvibeslab/agenticos_content/blob/ecbc919c0b0c73bad22db7cafe06939ddc184ade/proyectos/2026-12-simulacion-taller-ia/resultados-simulacion-agentes.md — resultados-simulacion-agentes.md
[3] https://github.com/softvibeslab/agenticos_content/blob/ecbc919c0b0c73bad22db7cafe06939ddc184ade/proyectos/2026-12-simulacion-taller-ia/modelo/difusion.py — modelo/difusion.py
