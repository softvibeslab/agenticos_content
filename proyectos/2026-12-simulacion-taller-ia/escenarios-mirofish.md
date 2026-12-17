# Escenarios para MiroFish

MiroFish simula agentes que conversan en una plataforma social (publicaciones, respuestas, cambios de opinión),
no una reunión de Zoom en vivo. Por eso usamos dos escenarios.

## Escenario A · El chat del taller

Material: `semilla-taller.md` + `oferta-privada.md` (VPS).

Requisito de predicción (pegar tal cual en MiroFish):

> Simula a 18 personas de Playa del Carmen y el resto de México, amigos y familia de Chris y Roger, que asisten
> a un taller gratis de 90 minutos por Zoom sobre cómo poner a trabajar a la IA. Usa los perfiles de la tabla de
> asistentes. Cada ronda es un bloque del guion (0 a 9). En cada ronda, cada persona decide si sigue atenta,
> qué escribe en el chat y si se va. En el bloque 8 se les invita a ser afiliados fundadores escribiendo AFILIADO.
> Predice: en qué bloque se pierde la atención, qué objeciones salen, cuántas personas escriben AFILIADO y por qué,
> cuántas probarían la app dejando método de pago, y qué cambios al guion y a la oferta subirían esos números.
> Responde en español.

Configuración sugerida: 18 agentes, 10 rondas (una por bloque).

## Escenario B · La invitación de afiliados en grupos

Material: el mismo.

Requisito de predicción:

> Seis afiliados fundadores (Kevin, Paola, Omar, Ana, Javier y Fernanda, de la tabla de perfiles) comparten en sus
> grupos de WhatsApp e Instagram la invitación a la clase gratis en vivo de enero y al programa de 30 días.
> Simula cómo reacciona la gente de esos grupos (anfitriones de Airbnb, promotores de eventos, vendedores, mamás
> emprendedoras, dueños de PyMEs y nómadas digitales de Playa del Carmen). Predice: qué mensajes funcionan mejor,
> qué objeciones salen (precio, desconfianza, "suena a multinivel"), cuántas personas se registran a la clase
> y cuántas comprarían el programa. Responde en español.

Configuración sugerida: 60 a 100 agentes, hasta 20 rondas en la primera corrida (el README de MiroFish recomienda
menos de 40 por el consumo).

## Escenario C · Embajadores difundiendo el taller público

Material: `semilla-taller.md`, `embajadores.json`, `compradores.md` y `oferta-privada.md` (VPS).

> El taller de amigos y familia se hizo el 15 de diciembre de 2026. Los 18 asistentes de `embajadores.json`, de seis
> nichos, quedaron como embajadores con comisión. Del 16 de diciembre al 14 de enero difunden el taller público
> gratis en sus redes (Instagram, TikTok, Facebook, LinkedIn y WhatsApp) con su mensaje de ejemplo. Su audiencia son
> los avatares de `compradores.md`. Simula la conversación en esas redes durante posadas, fin de año y la cuesta de
> enero. Predice cuántas personas se registran, cuántas asisten, qué embajadores mueven más, qué objeciones salen y
> qué fecha da más asistentes. Compara con `modelo/resultados-difusion.json`. Responde en español.

Configuración sugerida: 100 a 150 agentes, 20 rondas (una ronda aprox. cada día y medio).
