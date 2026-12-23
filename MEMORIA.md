# MEMORIA · Dauntless Reforged (Auditoría, Mecánicas Verificadas y Decisiones)

Última actualización: 2026-12-23

## 1. Origen del proyecto

Juan tenía un artefacto previo hecho en Claude (`https://claude.ai/artifact/2g8PnBRCn3eTUZ9rVqZXY9#v112`) con builds de Dauntless Reforged 1.14 y 1.12.0, pero detectó inconsistencias importantes (por ejemplo, builds con **Crueldad 6/6** en armas que no hacen daño hiriente, o suposiciones sobre faroles, tónicos y omnicélulas sin verificar).

El 2026-12-19 se auditaron todas las mecánicas directamente contra:
- **Wiki oficial de Dauntless** (`dauntless.fandom.com`)
- **Base de datos oficial de Dauntless Builder Reforged v1.14.6** (`github.com/atomicptr/dauntless-builder`, archivos `weapons.json`, `armours.json`, `perks.json`, `cells.json`, `parts.json`, `lanterns.json`, `omnicells.json` y `codecs.ts`)

## 2. Mecánicas verificadas y errores corregidos

### A. Tipos de ataque por arma (Wiki)
- **Perforación (Herida 1.33×) + Ataque de Éter (+15 % daño/AS/MS/reg. stam 20 s):** **SOLO Pica de Guerra** (ataques ligeros) y **Cuchillas** (ataques pesados).
- **Corte (1.50× a partes separables):** Hacha, Espada, Cuchillas (ligeros), Pica (pesados).
- **Aplastamiento (1.33× Aturdimiento):** Golpeadores de Éter y Martillo.
- **Disparo (0 Herida, 0 Aturdimiento):** Repetidoras Ostianas (además no pueden correr desenfundadas → **Adrenalina** es prácticamente inútil, pero **Reciclaje +6 (+60 %)** en 1.14.6 es excepcional).

### B. Faroles en Reforged (tras el rework de 1.7.0)
Todos comparten **30 s de enfriamiento base** (acelerado al infligir daño con el arma) y una sola habilidad activa:
- **Bravura de Embermane:** ya **NO** da velocidad de ataque. Crea una bola de fuego que explota tras **4 s** (3250 daño ígneo). El artefacto anterior la ponía en todas las builds erróneamente.
- **Fervor de Shrike:** aura de **+15 % vel. de ataque y +15 % vel. de movimiento** por 10 s (clave con Impulso y Tempestad).
- **Rebeldía de Skarn:** 2500 daño Terra en 10 s + **30 escudos/s (máx. 600)** durante 25 s (clave con Bastión, Galvanizada y supervivencia en Revenant).
- **Ojo de Drask:** rayo eléctrico de 400 daño **multi-impacto instantáneo** al atravesar al Behemoth (~2000–2800 daño + proc eléctrico).
- **Brillo de Pangar:** pilar gélido de 2500 daño en 10 s + ralentización.
- **Florecimiento de Koshai:** desplazamiento + 2250 daño Terra + 15 % robo de vida 10 s (bloqueado durante Revenant).
- **Farol de andanada (Broadsides):** bomba tras 1 s (2750 daño) + **interrumpe Behemoths**.

### C. Fórmula de daño, Velocidad de Ataque y Tónicos
- **Daño de núcleo:** `(Base + BaseFlat) × AttType × Crit × rawDMG_Mult × Power_Mult`. Las ventajas de daño bruto (`Depredador`, `Frenético`, `Dominación`, `Adrenalina`, `Reciclaje`, `Crueldad`, `Tónico de Frenesí`) son **aditivas** entre sí; las categorías distintas son **multiplicativas**.
- **Velocidad de Ataque:** aditiva con **tope duro de +50 %**.
  - `Frenesí asesino` da **+15 % AS tanto en +3 como en +6** (20 s vs 40 s).
  - `Fundido` da +10 % AS y +10 % MS por corazón durante 8.5 s (2 corazones/23 s en +3; 3 corazones/16 s en +6).
- **Tónicos (fórmula exacta, no `×1,25 / ×1,45`):**
  - **Tónico de Frenesí:** +15 % daño (+30 % enfurecido) 60 s → con **Catalizador +6** (+60 %): +24 % (+48 % enfurecido) 96 s.
  - **Tónico Blitz:** +15 % AS 60 s → con **Catalizador +6**: +24 % AS 96 s (sujeto al tope de +50 %).
  - **Tónico de Éter:** +100 % recarga de farol 60 s → con **Catalizador +6**: +160 % 96 s.

### D. Especiales, Mods y Efectos Únicos de Vínculo (weapons.json + parts.json)
- **Shrowd (`Astucia +3`):** `+50 % daño por debajo del 20 % de vida`. En **1.14.6**, combinado con **Fuego +6** (drena 5 % HP/golpe hasta 1 HP sin matarte ni romper Depredador, +20 % AS y +30 % MS para Impulso +6), activa el +50 % casi toda la cacería (~88 % uptime) y es el techo absoluto de DPS en 6 de las 7 armas (Cuchillas, Golpeadores, Martillo, Hacha, Espada y Repetidoras). **Incompatibilidad clave:** Fuego NO sirve con Revenant porque a 1 HP no puedes drenar 500 HP para invocar los 5 zarcillos. En **1.12.0** (sin Fuego), Shrowd no es fiable (<20 % HP depende de recibir golpes o múltiples cargas de Revenant).
- **Rezakiri (`Astucia +3`):** `12 % de probabilidad de golpe doble` → multiplicador real `×1,12` sobre todos los golpes del arma (líder en 1.12.0 y con tónicos).
- **Riftstalker (`Frenesí asesino +3`):** orbes de sombra (`+2,25 %` c/u, se duplica con ≥5 orbes → `+22,5–31,5 %` en armas rápidas).
- **Hellion (`Dominación +3`):** cada 8.º golpe inflige `+225 daño plano + gran daño ígneo` (fuerte en armas rápidas, flojo en Hacha/Martillo).
- **Sahvyt (`Pulso +3`):** bumerán eléctrico de `325` daño multi-impacto (esquivar reduce CD).
- **Frostwülf (`Galvanizada +3`):** géiser tras farol + `125` escudos acumulables (máx. 600) → mejor vínculo para Bastión + Galvanizada.
- **Especiales y Mods verificados:**
  - **Pica:** `Manantial salvaje` (+30 % prob. crítico en aura 10 s, superior a Salto imprudente con Impulso/Astucia) + `Cabeza de lanza de verdugo` (+8 % × 5 = +40 % daño).
  - **Espada:** `Sobrecarga vengadora` (+20 % AS durante Sobrecarga — contado hacia el tope de +50 % AS — + contraataque 800 daño) + `Núcleo de hoja dinámico` (+30 % siguiente combo de Valor).
  - **Repetidoras:** `Cámara de tirador` (+60 % daño de disparos a la parte marcada 10 s) + `Empuñadura de capitán` (+15 % AS 15 s) + `Cargador táctico` (-4 s CD al recargar potenciado en 0 balas).
  - **Golpeadores:** `Rayo adamante` (900 → 1800 daño objetivo único) + `Placa de golpe ciclónica` (+15 % daño).
  - **Martillo:** `Rompetierras poderoso` + `Cargador antiguo` (+300 % bono de munición cargada con éter).
  - **Hacha:** `Embate siniestro` + `Cilindro sobrecargado` (4.ª acumulación de Determinación = +75 % daño bruto).
  - **Cuchillas:** `Danza del segador` + `Hojas de huracán`.

## 3. Estado específico de la versión 1.12.0 de Juan

- **Células disponibles (66):** `Acidic, Adrenaline, Aegis, Aetherborne, Aetherhunter, Aetheric Attunement, Aetheric Evasion, Agility, Assassin's Frenzy, Assassin's Vigour, Barbed, Berserker, Bladestorm, Bloodless, Cascade, Catalyst, Conditioning, Conduit, Cunning, Deconstruction, Endurance, Energized, Engineer, Evasion, Evasive Fury, Fireproof, Fleet Footed, Fortress, Galvanized, Grace, Guardian, Insulated, Invigorated, Knockout King, Lucent, Medic, Mender, Merciless, Molten, Nimble, Nine Lives, Omnisurge, Overpower, Pacifier, Parasitic, Predator, Pulse, Rage, Ragehunter, Relentless, Rushdown, Savagery, Sharpened, Shellshock Resist, Sprinter, Strategist, Stunning Vigour, Sturdy, Swift, Tactician, Tenacious, Tough, Vampiric, Warmth, Weighted Strikes, Zeal`.
- **Células excluidas (15 del Guantelete, parches 1.12.3–1.14.3):** `Stop, Drop, Roll, Reduce, Reuse, Recycle, Earth, Water, Fire, Impulse, Inertia, Conservation, Pack Caller, Pack Walker, Pack Hunter`.
- **Armas de evento excluidas en 1.12.0:** `Silver Sword` (Frostfall 1.12.x) y `Golden Claws` (Springtide 1.13.x). Todos los Behemoths de Reforged (Phaelanx 1.7.4, Sahvyt 1.8.3, Frostwülf 1.8.4, Alyra 1.10.3, Fenroar 1.11.4) ya existían antes de 1.12.0.
- **Omnicélulas en 1.12.0 (confirmadas por Juan en su juego):**
  - **Tempestad:** +5 % daño de embestida por cada 1 % vel. mov., **4 s CD** (en 1.14.6 es +3 % y 6 s).
  - **Bastión:** 175 % de los escudos consumidos, **30 s CD** (en 1.14.6 es 200 % y 20 s).
  - **Revenant:** 10 s CD, estado ~21 s con orbes → ciclo práctico ~25 s.
  - **Glacial y Artificiero:** iguales a 1.14.6.
  - **Disciplina:** Juan aún no la tiene desbloqueada en 1.12.0 (aparece marcada con aviso y alternativas inmediatas con Revenant/Tempestad).

## 4. Auditoría exhaustiva combinatoria (2026-12-23)

Se reemplazó la generación por plantillas manuales en `scripts/optimizer.py` por un **buscador combinatorio exhaustivo** (Beam Search sembrado con pares sinérgicos + búsqueda local legal 1-opt `-3/+3` y 2-opt `-6/+6` y `-3,-3/+6`, probando los 7 faroles, todos los especiales/mods viables y todos los vínculos en `weapons.json`). Hallazgos clave corregidos en esta pasada:

- **Física real de faroles (Wiki Reforged post-1.7.0):** el enfriamiento base es de **30 s** (~25 s en combate activo, con tasa de carga aditiva para `Afinación aethérica` +20 %/+50 %, `Evasión aethérica`, `Omnioleada +6` y `Tónico de Éter`), y el daño directo del farol es daño plano de objeto (**no hace crítico ni escala con Depredador/Frenético**, solo con `Fervor`). Al corregir esto, **Fervor de Shrike** (+15 % AS/+15 % MS) y **Farol de andanada** (2750 + interrupción) pasaron a liderar en DPS puro, y **Rebeldía de Skarn** queda en Bastión/builds seguras.
- **Bastión sin doble conteo de escudos:** evalúa de forma honesta `max(retener escudos para Galvanizada, golpear en CD reduciendo escudos medios a ~55 %)`.
- **Efectos únicos de armas por clase verificados en `weapons.json`:**
  - **Drask / Drask Truenoprofundo (`Aetheric Attunement +3` vs `Aetheric Evasion +3`):** el bono de `+30 % daño a Cabezas` aplica a **Hacha, Martillo, Golpeadores y Repetidoras** (no solo Hacha/Martillo); Espada, Cuchillas y Pica llevan Colas.
  - **Hellion:** conteo exacto de golpes por arma (5.º en Hacha/Martillo, 8.º en Espada/Golpeadores, 10.º en Repetidoras, 15.º en Cuchillas/Pica).
- **Splits `+3/+6`, células omitidas y mods nuevos:** el buscador incorporó `Omnioleada`, `Fervor (Zeal)`, `Velocista (Sprinter)`, `Evasión aethérica`, `Energizada`, `Cascada`, `Hojas dentadas` (Cuchillas de herida), `Cargador extendido` (Martillo) y repartos `6/6/6/6/3/3/3/3` (`Reciclaje +3`, `Frenético +3`, `Reutilización +3`, `Pies ligeros +3`, `Fuego +3`, `Depredador +3`).
- **Ganancias medidas (manzanas con manzanas bajo el mismo modelo corregido):**
  - **1.12.0 Sin tónicos:** +1,3 % a +4,8 % en las 7 armas (Tempestad +5 %/4 s lidera las 7 armas).
  - **1.12.0 Con tónicos:** +4,4 % a +9,3 % en las 7 armas (hasta +394 DPS en Pica y +280 DPS en Martillo con Cargador extendido).
  - **1.14.6 Sin tónicos:** +10,8 % a +21,9 % en las 7 armas (+402 a +698 DPS; +271 a +782 DPS en builds estándar sin Fuego).
  - **1.14.6 Con tónicos:** +12,7 % a +25,0 % en las 7 armas (+524 a +905 DPS; hasta +1.235 DPS en Espada estándar).

## 5. Verificación y publicación

- **344 builds generadas y verificadas** con `scripts/verify_builds.py` (`Errors: 0`), cubriendo:
  - Las 7 armas (sin/con tónicos) en 1.14.6 y 1.12.0 con **hasta 6 variantes top organizadas por estilo** en cada tarjeta (`#1` techo + Combos y Críticos + Segura sin Depredador + distintas Omnicélulas y vínculos) y **guía desplegable de combate, estilo y rotación** adaptada a cada build.
  - Nueva pestaña **Guías (EXP y Cofres)** en `index.html`: ruta exacta de EXP 1→20 (regla +5 niveles / 225 XP, Escaladas 1–13 y 10–50, semáforo de Behemoths rápidos vs. lentos) y **mapa táctico interactivo SVG** de los 10 cofres de *Puesto Boreal* (`6,13 cofres/min`) + build legal de velocidad (+119,75 % MS + doble salto Fenroar).
  - Las 6 omnicélulas, incluyendo soporte de **2 ventajas innatas** para **La Espada de plata** (`Guardián +3` + `Galvanizada +3` = 39 pts, `+50 % escudos` en Bastión 1.14.6).
  - Todas las **23 familias de vínculos de armas** (incluidas subespecies como Drask Truenoprofundo) clasificadas en Tier S–D.
  - Pestaña **Por Elemento del Behemoth** (ventaja elemental `+80 Poder ≈ +12 % daño real` para los 6 elementos) y toggles en vivo de **Reforja 10** y **Equipo 4J**.
- **Repositorio GitHub:** `https://github.com/JuanBoya7/dauntless-tier-list`
- **Web (GitHub Pages):** `https://juanboya7.github.io/dauntless-tier-list/`
