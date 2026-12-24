# Changelog

Todos los cambios notables en **Skyblock Serie** se documentan en este archivo.
El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y [Semantic Versioning](https://semver.org/).

## [0.1.2] - 2026-12-24

### Corregido
- **Etiqueta legible de próximo evento en el sidebar:** reemplazados `Prox_Evt_m` y `Day` por `scoreboard players display name` persistentes en español (`Dia`, `SkyCoins`, `Nivel Isla`, `Misiones`, `Muertes`, `Prox. Evento (min)` / `Evento (Pausa)`), sin reiniciar `* sb_sidebar` cada segundo.
- **Redondeo de minutos restantes:** ahora se calcula `(#timer + 1199) / 1200` para evitar mostrar `0` durante el último minuto antes de un evento.

### Añadido
- **Gestor local de respaldos y reinicio (`tools/manage_save.py`):** subcomandos `backup`, `list`, `restore`, `reset` (con respaldo automático previo y verificación de `session.lock`) y `self-test` integrado en CI.
- **Validaciones anti-regresión:** `tools/validate_skyblock.py` ahora comprueba JSON de `scoreboard players display name`, ausencia de `Prox_Evt_m`/`Day sb_sidebar` y presencia de `tools/manage_save.py`.

## [0.1.1] - 2026-12-24

### Corregido
- **Spam de Reto Diario cada segundo en Horizon 26.4.1:** reemplazado `time query day` (que devolvía ticks acumulados) por `time query gametime / 24000 + 1` en `util/update_day.mcfunction`, con migración automática de `#last_day`.
- **Detección de las 12 misiones (`sb_q1`..`sb_q12`):** inicializadas en `0` al unirse y comprobadas con `unless score @s sb_qN matches 1..2` para soportar partidas ya iniciadas.
- **Seguimiento del Reto Diario:** corregida la referencia `@s sb_daily_id` → `#daily sb_daily_id` en ventas de tienda y añadido progreso por diferencia diaria (`sb_daily_base` / `quests/daily_snapshot`).
- **Crash al cargar `supply_drop.json` en 26.4.1:** añadido `"type": "minecraft:uniform"` en todos los proveedores numéricos de loot tables y `bonus_rolls: 0.0`.
- **Enrutamiento `/trigger` y sintaxis 26.4.1:** `/trigger sb_shop`, `/trigger sb_quest` y `/trigger sb_event` abren su menú directamente al enviarse con valor `1`; corregidos `CustomName` a compuesto SNBT y `run unless` en generación de champiñacas.

### Añadido
- Soporte CLI `--output` y `--datapack-only` en `tools/build_skyblock_world.py` y `--world-dir` en `tools/validate_skyblock.py`.
- Reglas anti-regresión en `validate_skyblock.py` para `time query day`, `matches 0` en misiones y `@s sb_daily_id`.
- Estructura completa de repositorio público con GitHub Actions CI, plantillas de issues/PR y licencia MIT.

## [0.1.0] - 2026-12-24

### Añadido
- Generador determinista de mundo en vacío (`level.dat`, `world_gen_settings.dat`, `game_rules.dat`) para Minecraft 26.4.1 (`DataVersion: 5141`).
- Datapack nativo `skyblock_serie` (formato `129`) con islas del Overworld, islas del Nether en vacío, isla secreta oculta, economía, tienda, 12 misiones, logros, rangos, 5 eventos automáticos y panel de serie/audiencia.
