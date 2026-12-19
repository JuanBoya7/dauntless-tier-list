# MEMORIA · Dauntless Reforged (Auditoría, Mecánicas Verificadas y Decisiones)

Última actualización: 2026-12-19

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

### D. Especiales y Mods corregidos al meta real
- **Martillo:** `Rompetierras poderoso` + `Cargador antiguo` (en lugar de Salva conmocionante).
- **Hacha:** `Embate siniestro` + `Cilindro sobrecargado` (4.ª acumulación de Determinación = +75 % daño bruto, en lugar de Embate incesante).
- **Pica:** `Salto imprudente` + `Cabeza de lanza de verdugo`.
- **Cuchillas:** `Danza del segador` + `Hojas de huracán`.
- **Golpeadores:** `Choque del titán` + `Placa de golpe ciclónica`.
- **Espada:** `Sobrecarga vengadora` + `Núcleo de hoja dinámico`.
- **Repetidoras:** `Cámara de tirador` + `Empuñadura de capitán` + `Miras de precisión`.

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

## 4. Verificación y publicación

- **180 builds generadas y verificadas** con `scripts/verify_builds.py` (`Errors: 0`).
- **Repositorio GitHub:** `https://github.com/JuanBoya7/dauntless-tier-list`
- **Web (GitHub Pages):** `https://juanboya7.github.io/dauntless-tier-list/`
