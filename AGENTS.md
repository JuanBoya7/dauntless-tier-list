# AGENTS.md · Dauntless Reforged (Tier List y Builds Verificadas)

Proyecto personal de Juan para mantener una **Tier List y optimizador de builds de Dauntless Reforged** verificado contra mecánicas reales del juego (Wiki oficial + base de datos de Dauntless Builder v1.14.6), cubriendo:
1. **Reforged 1.14.6 (Definitiva):** todas las 81 células (incluidas las del Guantelete).
2. **Reforged 1.12.0 (Versión de Juan):** restringida estrictamente a sus **66 células disponibles**, sin armas de evento posteriores a 1.12.0 y con los valores reales de sus omnicélulas en 1.12.0.

## Estructura de la carpeta

- `index.html`: recurso web interactivo autocontenido (publicado en GitHub Pages).
- `MEMORIA.md`: registro detallado de mecánicas verificadas, inconsistencias corregidas del artefacto anterior de Claude, lista de 66 células de 1.12.0 y decisiones.
- `scripts/optimizer.py`: motor de cálculo de DPS por arma + solucionador exacto de equipo legal + codificador Sqids v8 de Dauntless Builder.
- `scripts/build_html.py`: genera `index.html` a partir de `data/optimized_data.json`.
- `scripts/verify_builds.py`: decodifica el 100 % de las builds generadas y verifica ranuras de células, suma exacta 36/36, exclusión de heridas en armas no perforantes y legalidad en 1.12.0.
- `data/db/`: copia local de la base de datos oficial de `atomicptr/dauntless-builder` (`Reforged v1.14.6`).
- `data/optimized_data.json`: salida estructurada de las 180 builds verificadas.

## Reglas obligatorias al modificar builds o cálculos

1. **Nunca suponer mecánicas:** cualquier cambio en armas, células, faroles, omnicélulas o tónicos se verifica primero en `data/db/*.json` o en la Wiki oficial de Dauntless.
2. **Daño hiriente estricto:** `Savagery` (Crueldad) y `Relentless` (Implacable) solo aplican de forma nativa a **Pica de Guerra** y **Cuchillas** (únicas armas con ataques de Perforación). Nunca asignarlas a Hacha, Espada, Martillo, Golpeadores o Repetidoras en solitario.
3. **Tope de velocidad de ataque:** aditiva con tope duro en **+50 %**. `Assassin's Frenzy` da +15 % tanto en +3 como en +6 (solo cambia duración 20 s → 40 s).
4. **Reglas de 1.12.0:** solo usar las 66 células de `AV_112`, excluir `Silver Sword` y `Golden Claws`, y mantener los valores reales del juego de Juan (**Tempestad +5 %/1 % vel. mov. y 4 s CD**; **Bastión 175 % y 30 s CD**).
5. **Flujo obligatorio tras cualquier cambio:**
   ```powershell
   python scripts/optimizer.py
   python scripts/verify_builds.py
   python scripts/build_html.py
   ```
   Solo si `verify_builds.py` termina con `Errors: 0` se hace commit y push a GitHub (`JuanBoya7/dauntless-tier-list`).
6. **Publicación web:** GitHub Pages sirve `index.html` desde la rama `main` raíz (`https://juanboya7.github.io/dauntless-tier-list/`).
