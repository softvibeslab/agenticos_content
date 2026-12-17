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
