# Material semilla · Simulación del Taller IA de AgenticOS
(Paquete público para simular el taller antes de la nueva fecha. Sirve igual para MiroFish o para una simulación con agentes. Resumen del guion y la oferta del taller. Fecha propuesta, sin confirmar: martes 22 dic 2026, 20:00 Cancún / 19:00 CDMX.)

## 1. El evento
- Taller "De preguntarle a la IA a ponerla a trabajar". 90 min por Zoom, gratis, privado, para amigos y familia (friends and family). Lo dan Chris (equipos de ventas en Cancún) y Roger (agentes de IA en producción en Softvibes Lab).
- Público: personas en México (muchas de Playa del Carmen) que ya usan ChatGPT, Gemini o Claude y no programan. Asistencia estimada: ~18 en vivo.
- Invitación: personal por WhatsApp, más un Reel en Instagram ("comenta TALLER").
- Al final, todos quedan invitados a ser afiliados fundadores de AgenticOS.

## 2. Guion (bloque, minuto, qué pasa)
0. Sala abierta (-10): "Escriban en el chat desde dónde nos ven y a qué se dedican."
1. Bienvenida y promesa (0-5, Chris): "Hoy pasamos de preguntarle a la IA a ponerla a trabajar. Te llevas 3 tareas de tu semana que un agente puede hacer, aprendes a darle instrucciones y revisar, y ves cuándo no usarla. Al final te contamos cómo seguir en enero." La sesión se graba.
2. El problema (5-12): la IA no conoce tu negocio, cada conversación empieza de cero. Encuesta en el chat: "¿Cuántas horas a la semana se te van en correos, reportes y respuestas que se parecen? Escribe un número."
3. Preguntar contra delegar (12-25, Roger): Demo 1 en vivo con el correo de una clienta (Laura Méndez, Hotel Arrecife, pide 40 uniformes bordados antes del 20 de enero). Primero "¿qué le contesto?" (respuesta genérica), luego como tarea completa con reglas. Lámina con 3 tareas: ordenar la bandeja, notas de junta a pendientes, reporte semanal.
4. Instrucciones y revisión (25-40, Roger): fórmula de 5 partes (quién es, qué tarea, con qué datos, qué entregar, qué no hacer). Demo 2: cotización de 40 piezas a MX$420 = MX$16,800. Lista de revisión de 4 puntos (cifras, datos del cliente, promesas de fecha o precio, tono). Error esperado: prometer entrega que no cumple 15 días hábiles.
5. Armamos un agente sencillo (40-58, Roger): Demo 3, crear un "Cotizador" (proyecto de Claude, GPT personalizado o Gem; herramienta aún sin confirmar), pegar instrucciones fijas, subir lista de precios, probar con "60 uniformes para el 30 de enero". Regla de oro: "Lee y propone. Lo sensible lo apruebas tú."
6. Tu turno (58-68): cada quien escribe en el chat la tarea que quiere dejar de hacer a mano; Chris elige 1-2 y Roger escribe la instrucción en vivo. Criterios: se repite cada semana, tienes los datos, revisas en menos de 5 min, un error no cuesta caro.
7. Cuándo NO usar IA (68-75, Chris): contraseñas y datos de clientes, decisiones legales/fiscales/salud, enviar o pagar sin ver, cifras sin comprobar. Demo: pedir al Cotizador un precio que no está en la lista.
8. Invitación a ser afiliado fundador (75-83, Chris): "Este taller lo hicimos para ustedes y no les cuesta nada. Les pedimos una cosa: si conocen a alguien a quien esto le serviría, recomiéndenlo. Todos pueden ser afiliados fundadores: por cada persona que entre al programa de 30 días en enero ganan [COMISIÓN]." Apuntarse: escribir AFILIADO en el chat o por WhatsApp con nombre y correo (aún no hay formulario ni enlace de Hotmart).
9. Preguntas y cierre (83-90): tarea de la semana, delegar la primera de sus 3 tareas.

## 3. Oferta de afiliado fundador
Las cifras de la oferta (comisiones, precio del programa, precio de la app y fechas de cobro) no se publican aquí porque el repositorio es público. Están en el archivo privado `oferta-privada.md` dentro de la carpeta del experimento en el VPS (ver `HERMES.md`). Para la simulación, la estructura es:
- Sin costo para el asistente. Comisión por cada venta del programa "Implementa tu primer flujo de trabajo con IA en 30 días, con acompañamiento" (garantía de 14 días, venta después de una clase gratis en vivo en enero). Se cobra por Hotmart.
- Comisión recurrente por cada mensualidad de la app AgenticOS que pague quien entre con su enlace.
- Acompañamiento de Chris y Roger y guía de Softvibes Lab para convertir su experiencia en una skill vendible.
- App AgenticOS: prueba de 3 días con método de pago en Stripe y cobro mensual automático al terminar.
- Sin definir todavía: si hay que tomar el programa para recomendarlo, cuándo paga Hotmart, dónde se cancela la app y la fecha de cierre para apuntarse.

## 4. Nichos del público (Playa del Carmen, supuestos de los grupos de WhatsApp)
1. Bienes raíces y rentas vacacionales: interesados a cualquier hora, la misma ficha en dos idiomas, seguimiento perdido.
2. Bienestar holístico, terapeutas y retiros: anunciar cada sesión desde cero, confirmar y cobrar uno por uno, clientes que no vuelven.
3. Eventos, fiestas y vida nocturna: el mismo flyer en muchos grupos, las mismas preguntas, no saber qué promo funcionó.
4. Emprendedores digitales, creativos y tech: propuestas a mano, prospección sin sistema, cobranza.
5. Comercio local, comida y oficios: pedidos por WhatsApp mientras atienden, pedido a proveedores de memoria.
6. Empleados y profesionistas: bandeja que se come la mañana, notas de junta, reporte semanal.

## 5. Perfiles de asistentes (18, para la simulación)
Todos conocen a Chris o a Roger. Datos inventados.
| # | Nombre | Edad | Nicho | Relación | Uso de IA | Rasgo |
|---|---|---|---|---|---|---|
| 1 | Mariana | 38 | Bienes raíces (agente) | amiga de Chris | ChatGPT gratis, diario | muy ocupada, entra desde el celular |
| 2 | Kevin | 44 | Rentas vacacionales (5 Airbnb) | primo de Roger | ChatGPT Plus | práctico, pregunta por precios |
| 3 | Lucía | 52 | Bienes raíces (desarrolladora) | conocida de ventas | casi no la usa | escéptica, teme errores con clientes |
| 4 | Andrea | 33 | Bienestar (yoga y retiros) | amiga | Gemini, poco | cálida, no le gusta vender |
| 5 | Diego | 41 | Bienestar (terapeuta) | amigo de la familia | ChatGPT para textos | cuidadoso con datos de pacientes |
| 6 | Paola | 29 | Eventos (promotora) | amiga de Roger | ChatGPT diario | red grande, impaciente |
| 7 | Luis | 35 | Eventos (DJ y escuela de baile) | conocido | casi nada | entra tarde, se distrae |
| 8 | Sofía | 31 | Emprendedora digital (diseño) | amiga | Claude y ChatGPT | ya sabe bastante, puede aburrirse |
| 9 | Javier | 46 | Agencia pequeña de marketing | excompañero | ChatGPT Plus | busca oportunidad de negocio |
| 10 | Fernanda | 27 | Nómada digital (freelance) | amiga de amiga | ChatGPT | buen público para afiliada |
| 11 | Don Raúl | 61 | Ferretería | tío de Chris | no la usa, su hija sí | entra por compromiso |
| 12 | Gaby | 39 | Fonda y comida | vecina | ChatGPT para menús | atiende el negocio a la hora del taller |
| 13 | Héctor | 48 | Técnico de aire acondicionado | conocido | casi nada | pregunta si sirve por WhatsApp |
| 14 | Carla | 36 | Empleada (gerente de hotel) | hermana de Roger | ChatGPT en el trabajo | le preocupan políticas de su empresa |
| 15 | Omar | 30 | Empleado (ventas) | equipo de Chris | ChatGPT diario | quiere ganar comisiones |
| 16 | Valeria | 25 | Empleada administrativa | prima | ChatGPT | tímida en el chat |
| 17 | Ricardo | 55 | Contador independiente | amigo de la familia | lo prueba a veces | desconfía de "ganar dinero recomendando" |
| 18 | Ana | 34 | Mamá emprendedora (venta por catálogo) | amiga | ChatGPT | mucha red en WhatsApp, poco tiempo |

## 6. Preguntas de la simulación
1. ¿En qué bloque se pierde la atención de cada quien, y quién se va antes del bloque 8 (minuto 75)?
2. ¿Qué escriben en el chat y qué objeciones salen en cada bloque?
3. ¿Quién escribe AFILIADO, quién no, y por qué?
4. ¿A quién recomendaría cada afiliado y con qué palabras? ¿Cuántas ventas del programa son realistas en enero?
5. ¿Quién probaría la app (método de pago en Stripe, cobro automático después de 3 días)?
6. ¿Qué cambiarías del guion, de la invitación y de la oferta para la nueva fecha?
