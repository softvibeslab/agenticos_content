# Simulación del Taller IA de AgenticOS (pre mortem)

**Estado:** en preparación · diciembre 2026
**Rama:** `experimento/mirofish-taller`

El taller "De preguntarle a la IA a ponerla a trabajar" no se hizo el 15 de diciembre. Antes de la nueva fecha
(por confirmar) lo simulamos para encontrar qué puede fallar: atención por bloque, objeciones, quién se apunta
como afiliado fundador y qué cambiar del guion.

## Archivos

| Archivo | Qué es |
|---|---|
| `semilla-taller.md` | Material semilla: evento, guion por bloques, estructura de la oferta, nichos, 18 perfiles inventados y preguntas |
| `escenarios-mirofish.md` | Los dos escenarios y los requisitos de predicción para MiroFish |
| `resultados-simulacion-agentes.md` | Primera simulación (17 dic), hecha por Claude con agentes propios, sin costo |
| `HERMES.md` | Instrucciones para que Hermes cree y corra el experimento en MiroFish en el VPS de AgenticOS |

Las cifras privadas de la oferta (comisiones y precios) **no están en este repo**, porque es público.
Viven solo en el VPS, en `oferta-privada.md` dentro de la carpeta del experimento.

## Importante

- Todos los asistentes y resultados son **simulados**: hipótesis para revisar, no datos reales.
- Correr MiroFish usa el modelo de IA configurado en el VPS y tiene costo por corrida (estimado USD 1 a 3).

## Enlaces

- Pre mortem simulado (Claude Doc): https://claude.ai/artifact/4bGdMQQRNS2JswBy1bf7sj
- MiroFish: https://github.com/666ghj/MiroFish

## Experimento 2 · Embajadores y taller público (17 dic)

Supuesto: el taller de amigos y familia del 15 de diciembre sí se hizo; los 18 invitados (3 por nicho) son
embajadores y difunden el próximo taller público en sus redes.

| Archivo | Qué es |
|---|---|
| `embajadores.json` | 18 avatares de embajadores con su red, canal, probabilidad de activarse y encaje |
| `compradores.md` | 6 avatares de comprador, uno por nicho, y sus patrones en común |
| `modelo/difusion.py` | Modelo Monte Carlo de difusión: `python3 modelo/difusion.py embajadores.json salida.json` |
| `modelo/resultados-difusion.json` | Resultados por fecha (percentil 10, mediana, percentil 90) |

Resultado: unos 28 asistentes el jueves 14 de enero con los embajadores tal como están, unos 67 con kit
(enlace, mensajes y recordatorios). Doc con el análisis: https://claude.ai/artifact/XhkTB6SSJB5iT9caKpYEAn
