# Instrucciones para Hermes · Experimento MiroFish del taller

Hola Hermes. Este es el contexto para crear el experimento en el MiroFish del VPS de AgenticOS.
Lee primero `README.md`, `semilla-taller.md` y `escenarios-mirofish.md` de esta carpeta.

## Qué hacer

1. **Revisa MiroFish en el VPS:** dónde está instalado, que esté corriendo y qué modelo y proveedor usa
   (`LLM_MODEL_NAME`, `LLM_BASE_URL`) y si usa Zep o Neo4j. No cambies llaves ni configuración.
2. **Arma la carpeta del experimento** en el VPS, por ejemplo `/root/experimentos/mirofish-taller/`, con:
   - `semilla-taller.md` de esta rama.
   - `oferta-privada.md`: las cifras de la oferta. **No está en el repo** porque es público; se te entrega aparte.
     Si no lo tienes, avisa y no lo inventes.
3. **Crea primero el Escenario C** (embajadores difundiendo el taller público) en MiroFish, con `semilla-taller.md`,
   `embajadores.json`, `compradores.md`, `oferta-privada.md` y el requisito de predicción de `escenarios-mirofish.md`.
   Es el que más le interesa al equipo.
4. **Antes de simular, revisa el saldo de la llave de IA y avisa** el costo estimado y el modelo que se usará.
   Tope total: USD 3. Si la corrida pasa de USD 3 o el saldo no alcanza, no corras y avisa.
5. **Corre el Escenario C.** El Escenario A solo si el C salió bien y el costo total sigue dentro de USD 3.
6. **Guarda el reporte** en esta carpeta como `resultados-mirofish.md`, en esta misma rama
   (`experimento/mirofish-taller`). Antes de subirlo, quita cualquier cifra de comisión o precio
   (cámbiala por [COMISIÓN] o [PRECIO]), porque el repo es público. Compara contra `modelo/resultados-difusion.json` (asistentes por fecha) y `resultados-simulacion-agentes.md`.
7. **Avisa al terminar** por el canal de coordinación del equipo, con un resumen de 5 líneas y el costo real.

## Lo que no se hace

- No publicar nada en redes reales ni contactar personas reales: todo pasa dentro de la simulación.
- No subir a ningún repositorio `oferta-privada.md`, llaves, tokens ni correos.
- No hacer merge a `QA`, `dev`, `staging` ni `main`.
