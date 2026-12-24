# Guía de Contribución

¡Gracias por ayudar a mejorar **Skyblock Serie**!

## Flujo de desarrollo

1. Edita **siempre** el generador (`tools/build_skyblock_world.py`) en lugar de modificar únicamente los archivos generados dentro de `datapacks/skyblock_serie/`.
2. Regenera y valida antes de hacer commit:
   ```bash
   python tools/build_skyblock_world.py --datapack-only
   python tools/validate_skyblock.py
   ```
3. Prueba también un build limpio en una carpeta temporal (igual que el CI):
   ```bash
   python tools/build_skyblock_world.py --output /tmp/skyblock_test
   python tools/validate_skyblock.py --world-dir /tmp/skyblock_test
   ```
4. No subas archivos de tu partida local (`level.dat`, `dimensions/`, `players/`, `/data/`). Ya están ignorados en `.gitignore`.

## Convenciones de Minecraft 26.4.1

- `pack.mcmeta` usa `min_format: 129` y `max_format: 129`.
- Carpetas singulares (`function/`, `advancement/`, `loot_table/`, `tags/function/`).
- Eventos de texto en `snake_case` (`click_event`, `hover_event`).
- Proveedores numéricos de rango en loot tables con `"type": "minecraft:uniform"`.
- Usa `time query gametime` dividido por `24000` para calcular días (no `time query day`).

## Commits y Pull Requests

Usa [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `docs:`, `chore:`) y verifica que el workflow **Validate Skyblock Serie** pase en verde.
