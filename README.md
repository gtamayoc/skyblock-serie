# Skyblock Serie

[![Validate Skyblock Serie](https://github.com/gtamayoc/skyblock-serie/actions/workflows/validate.yml/badge.svg)](https://github.com/gtamayoc/skyblock-serie/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Minecraft](https://img.shields.io/badge/Minecraft-26.4.1%20%28Horizon%29-brightgreen)

Mapa **Skyblock dinámico 100% vanilla** diseñado para **Minecraft 26.4.1 (Horizon)** y optimizado para grabar o transmitir una serie en solitario con mecánicas estilo servidor multijugador e interacción con la audiencia (`giutaca123`).

Sin mods, sin plugins y sin servidores externos: todo corre con generación de vacío y un **datapack nativo** (formato `129`) acompañado de scripts en Python para generar y validar el mundo automáticamente.

## Características

- **Vacío real en Overworld y Nether + End vanilla:** listo para abrir con el datapack `skyblock_serie` ya habilitado.
- **Islas temáticas con biomas propios:** isla inicial clásica expandida + 6 islas flotantes en el Overworld (Desierto, Jungla, Taiga Nevada, Pantano, Setas/Minería y Santuario del Portal del End) + 4 islas en el Nether (Hub con portal pre-enlazado, Bosques Carmesí/Distorsionado, Fortaleza con Spawner de Blaze y Bastión).
- **Misterio oculto:** incluye un secreto escondido en el mapa con una recompensa especial para descubrir durante la serie (sin spoilers en este README).
- **Libro Guía interactivo y HUD lateral:** menú de 5 páginas con botones clickeables en chat (`/trigger`), scoreboard lateral con Día, SkyCoins, Nivel de Isla, Misiones, Muertes y tiempo al próximo evento.
- **Economía `SkyCoins` y Tienda:** 6 ventas de recursos (con bono `+50%` en *Fiebre de Oro*) y 13 compras (básicos, huevos de mobs/aldeano, especiales y ticket de ruleta).
- **Misiones, Reto Diario, Logros y Rangos:** 12 misiones en 4 tiers, reto diario rotativo basado en progreso real del día, pestaña propia **"Skyblock Serie"** en Logros (`L`) y 5 rangos (`[Novato]` → `[Leyenda]`).
- **Eventos automáticos (15–20 min) y Panel de Serie:** *Supply Drop*, *Mercader Épico*, *Mini-Invasión*, *Fiebre de Oro* y *Ruleta del Destino*, más herramientas para audiencia (*Regalo de Suscriptor*, *Reto Express*, *Troll Seguro* y *Encuesta A vs B*).

## Inicio rápido (3 pasos)

Requiere **Python 3.12+** (solo librería estándar) y **Minecraft 26.4.1 / Horizon**.

```bash
# 1. Clona el repositorio dentro de tu carpeta saves/ de Horizon
git clone https://github.com/gtamayoc/skyblock-serie.git "Skyblock Serie"
cd "Skyblock Serie"

# 2. Genera los archivos NBT del mundo y el datapack
python tools/build_skyblock_world.py

# 3. Valida la integridad antes de abrir el juego
python tools/validate_skyblock.py
```

Después abre **Horizon → Un jugador → `Skyblock Serie`**.

## Actualizar una partida en curso sin perder progreso

Cuando hagas `git pull` de una mejora o corrección, regenera **solo el datapack** sin tocar tus construcciones, inventario ni `level.dat`:

```bash
python tools/build_skyblock_world.py --datapack-only
python tools/validate_skyblock.py
```

Dentro del juego ejecuta `/reload` (o sal y vuelve a entrar al mundo).

## Probar el mundo, guardar respaldos locales y reiniciar progreso

Puedes explorar y probar todo el mapa tranquilo y luego volver a un **Día 1 limpio** antes de grabar el Episodio 1 usando `tools/manage_save.py` (los respaldos se guardan en `.backups/`, ignorado por Git):

```bash
# Crear un respaldo local con nombre y nota
python tools/manage_save.py backup ep0-pruebas --note "Antes de reiniciar para grabar"

# Ver todos tus respaldos locales
python tools/manage_save.py list

# Restaurar un respaldo previo (crea copia de seguridad automática antes)
python tools/manage_save.py restore ep0-pruebas

# Reiniciar el mundo a Día 1 limpio (crea copia de seguridad automática antes)
python tools/manage_save.py reset
```

> **Nota:** Cierra el mundo en Horizon antes de ejecutar `restore` o `reset` para evitar conflictos con `session.lock`.

## Comandos `/trigger` disponibles

| Comando | Acción |
| --- | --- |
| `/trigger sb_menu` | Abre el menú principal en chat |
| `/trigger sb_shop` | Abre la tienda (compra/venta) |
| `/trigger sb_quest` | Abre las 12 misiones y el reto diario |
| `/trigger sb_event` | Abre el panel de serie y eventos |
| `/trigger sb_home` | Vuelve a la isla inicial (cooldown 30s, solo en suelo firme) |
| `/trigger sb_hud` | Muestra u oculta el panel lateral |
| `/trigger sb_book` | Entrega una nueva copia del Libro Guía |

## Contribuir

¿Encontraste un bug o tienes una idea para el mapa? Revisa [CONTRIBUTING.md](CONTRIBUTING.md) o abre un issue usando las plantillas del repositorio.

## Licencia

Distribuido bajo licencia [MIT](LICENSE).
