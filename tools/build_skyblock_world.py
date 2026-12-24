#!/usr/bin/env python3
"""Deterministic builder for the 'Skyblock Serie' Minecraft 26.4.1 (Horizon) map.

Creates NBT files (level.dat, world_gen_settings.dat, game_rules.dat) and the
complete native datapack `skyblock_serie` (pack format 129) inside:
    C:\\Users\\user\\AppData\\Roaming\\horizon\\saves\\Skyblock Serie

Uses Python standard library only.
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import struct
import time
from pathlib import Path
from typing import Any

WORLD_DIR = Path(__file__).resolve().parent.parent
DP_DIR = WORLD_DIR / "datapacks" / "skyblock_serie"
DATA_DIR = DP_DIR / "data"
SB_FN = DATA_DIR / "skyblock" / "function"
SB_ADV = DATA_DIR / "skyblock" / "advancement"
SB_LOOT = DATA_DIR / "skyblock" / "loot_table" / "chests"
MC_TAGS_FN = DATA_DIR / "minecraft" / "tags" / "function"


def configure_paths(world_dir: Path) -> None:
    global WORLD_DIR, DP_DIR, DATA_DIR, SB_FN, SB_ADV, SB_LOOT, MC_TAGS_FN
    WORLD_DIR = world_dir.resolve()
    DP_DIR = WORLD_DIR / "datapacks" / "skyblock_serie"
    DATA_DIR = DP_DIR / "data"
    SB_FN = DATA_DIR / "skyblock" / "function"
    SB_ADV = DATA_DIR / "skyblock" / "advancement"
    SB_LOOT = DATA_DIR / "skyblock" / "loot_table" / "chests"
    MC_TAGS_FN = DATA_DIR / "minecraft" / "tags" / "function"

DATA_VERSION = 5141
PACK_FORMAT = 129
WORLD_NAME = "Skyblock Serie"


# ---------------------------------------------------------------------------
# Minimal typed NBT writer (exact tag types matching Minecraft 26.4.1)
# ---------------------------------------------------------------------------
TAG_END = 0
TAG_BYTE = 1
TAG_SHORT = 2
TAG_INT = 3
TAG_LONG = 4
TAG_FLOAT = 5
TAG_DOUBLE = 6
TAG_BYTE_ARRAY = 7
TAG_STRING = 8
TAG_LIST = 9
TAG_COMPOUND = 10
TAG_INT_ARRAY = 11
TAG_LONG_ARRAY = 12


def B(v: int) -> tuple[str, int]:
    return ("B", int(v))


def S(v: int) -> tuple[str, int]:
    return ("S", int(v))


def I(v: int) -> tuple[str, int]:
    return ("I", int(v))


def L(v: int) -> tuple[str, int]:
    return ("L", int(v))


def F(v: float) -> tuple[str, float]:
    return ("F", float(v))


def D(v: float) -> tuple[str, float]:
    return ("D", float(v))


def STR(v: str) -> tuple[str, str]:
    return ("STR", str(v))


def IA(vals: list[int]) -> tuple[str, list[int]]:
    return ("IA", [int(x) for x in vals])


def LIST(elem_type: str, items: list[Any]) -> tuple[str, tuple[str, list[Any]]]:
    return ("LIST", (elem_type, items))


def CMP(mapping: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    return ("CMP", mapping)


_TYPE_ID = {
    "B": TAG_BYTE,
    "S": TAG_SHORT,
    "I": TAG_INT,
    "L": TAG_LONG,
    "F": TAG_FLOAT,
    "D": TAG_DOUBLE,
    "STR": TAG_STRING,
    "LIST": TAG_LIST,
    "CMP": TAG_COMPOUND,
    "IA": TAG_INT_ARRAY,
}


def _write_str(buf: io.BytesIO, s: str) -> None:
    enc = s.encode("utf-8")
    buf.write(struct.pack(">H", len(enc)))
    buf.write(enc)


def _write_payload(buf: io.BytesIO, tag: tuple[str, Any]) -> None:
    t, val = tag
    if t == "B":
        buf.write(struct.pack(">b", val))
    elif t == "S":
        buf.write(struct.pack(">h", val))
    elif t == "I":
        buf.write(struct.pack(">i", val))
    elif t == "L":
        buf.write(struct.pack(">q", val))
    elif t == "F":
        buf.write(struct.pack(">f", val))
    elif t == "D":
        buf.write(struct.pack(">d", val))
    elif t == "STR":
        _write_str(buf, val)
    elif t == "IA":
        buf.write(struct.pack(">i", len(val)))
        for x in val:
            buf.write(struct.pack(">i", x))
    elif t == "LIST":
        elem_type, items = val
        if not items:
            buf.write(struct.pack(">bi", TAG_END, 0))
        else:
            buf.write(struct.pack(">bi", _TYPE_ID[elem_type], len(items)))
            for item in items:
                _write_payload(buf, item)
    elif t == "CMP":
        for k, v in val.items():
            buf.write(struct.pack(">b", _TYPE_ID[v[0]]))
            _write_str(buf, k)
            _write_payload(buf, v)
        buf.write(struct.pack(">b", TAG_END))
    else:
        raise ValueError(f"Unsupported NBT tag type: {t}")


def write_nbt_gz(path: Path, root_compound: dict[str, Any], root_name: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    buf.write(struct.pack(">b", TAG_COMPOUND))
    _write_str(buf, root_name)
    _write_payload(buf, CMP(root_compound))
    with gzip.open(path, "wb") as gz:
        gz.write(buf.getvalue())


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def write_json(path: Path, data: Any) -> None:
    write_text(path, json.dumps(data, indent=2, ensure_ascii=False))


def write_mcfunction(rel: str, lines: list[str]) -> None:
    cleaned = [line.rstrip() for line in lines]
    write_text(SB_FN / f"{rel}.mcfunction", "\n".join(cleaned))


# ---------------------------------------------------------------------------
# 1. NBT World Files (level.dat, world_gen_settings.dat, game_rules.dat)
# ---------------------------------------------------------------------------
def build_nbt_files() -> None:
    now_ms = int(time.time() * 1000)

    level_dat = {
        "Data": CMP({
            "DataPacks": CMP({
                "Disabled": LIST("STR", [
                    STR("minecart_improvements"),
                    STR("redstone_experiments"),
                    STR("trade_rebalance"),
                ]),
                "Enabled": LIST("STR", [
                    STR("vanilla"),
                    STR("file/skyblock_serie"),
                ]),
            }),
            "DataVersion": I(DATA_VERSION),
            "GameType": I(0),
            "LastPlayed": L(now_ms),
            "LevelName": STR(WORLD_NAME),
            "ServerBrands": LIST("STR", [STR("horizon")]),
            "Time": L(0),
            "Version": CMP({
                "Id": I(DATA_VERSION),
                "Name": STR("26.4.1"),
                "Series": STR("main"),
                "Snapshot": B(0),
            }),
            "WasModded": B(0),
            "allowCommands": B(1),
            "difficulty_settings": CMP({
                "difficulty": STR("normal"),
                "hardcore": B(0),
                "locked": B(0),
            }),
            "initialized": B(1),
            "spawn": CMP({
                "dimension": STR("minecraft:overworld"),
                "pitch": F(0.0),
                "pos": IA([0, 65, 0]),
                "yaw": F(0.0),
            }),
            "version": I(19133),
            "version_history": LIST("I", [I(DATA_VERSION)]),
        })
    }
    write_nbt_gz(WORLD_DIR / "level.dat", level_dat)

    world_gen_settings = {
        "DataVersion": I(DATA_VERSION),
        "data": CMP({
            "bonus_chest": B(0),
            "dimensions": CMP({
                "minecraft:overworld": CMP({
                    "type": STR("minecraft:overworld"),
                    "generator": CMP({
                        "type": STR("minecraft:flat"),
                        "settings": CMP({
                            "biome": STR("minecraft:plains"),
                            "features": B(0),
                            "lakes": B(0),
                            "layers": LIST("CMP", [
                                CMP({
                                    "block": STR("minecraft:air"),
                                    "height": I(1),
                                })
                            ]),
                            "structure_overrides": LIST("STR", []),
                        }),
                    }),
                }),
                "minecraft:the_nether": CMP({
                    "type": STR("minecraft:the_nether"),
                    "generator": CMP({
                        "type": STR("minecraft:flat"),
                        "settings": CMP({
                            "biome": STR("minecraft:nether_wastes"),
                            "features": B(0),
                            "lakes": B(0),
                            "layers": LIST("CMP", [
                                CMP({
                                    "block": STR("minecraft:air"),
                                    "height": I(1),
                                })
                            ]),
                            "structure_overrides": LIST("STR", []),
                        }),
                    }),
                }),
                "minecraft:the_end": CMP({
                    "type": STR("minecraft:the_end"),
                    "generator": CMP({
                        "biome_source": CMP({
                            "type": STR("minecraft:the_end"),
                        }),
                        "settings": STR("minecraft:end"),
                        "type": STR("minecraft:noise"),
                    }),
                }),
            }),
            "generate_structures": B(0),
            "seed": L(2641123456789),
        }),
    }
    write_nbt_gz(WORLD_DIR / "data" / "minecraft" / "world_gen_settings.dat", world_gen_settings)

    # All 58 gamerules verified from Mundo nuevo (26.4.1 DataVersion 5141)
    game_rules = {
        "DataVersion": I(DATA_VERSION),
        "data": CMP({
            "minecraft:advance_time": B(1),
            "minecraft:advance_weather": B(1),
            "minecraft:allow_entering_nether_using_portals": B(1),
            "minecraft:block_drops": B(1),
            "minecraft:block_explosion_drop_decay": B(1),
            "minecraft:command_block_output": B(0),
            "minecraft:command_blocks_work": B(1),
            "minecraft:drowning_damage": B(1),
            "minecraft:elytra_movement_check": B(1),
            "minecraft:ender_pearls_vanish_on_death": B(1),
            "minecraft:entity_drops": B(1),
            "minecraft:fall_damage": B(1),
            "minecraft:fire_damage": B(1),
            "minecraft:fire_spread_radius_around_player": I(128),
            "minecraft:forgive_dead_players": B(1),
            "minecraft:freeze_damage": B(1),
            "minecraft:global_sound_events": B(1),
            "minecraft:immediate_respawn": B(0),
            "minecraft:keep_inventory": B(0),
            "minecraft:lava_source_conversion": B(0),
            "minecraft:limited_crafting": B(0),
            "minecraft:locator_bar": B(1),
            "minecraft:log_admin_commands": B(1),
            "minecraft:max_block_modifications": I(32768),
            "minecraft:max_command_forks": I(65536),
            "minecraft:max_command_sequence_length": I(65536),
            "minecraft:max_entity_cramming": I(24),
            "minecraft:max_snow_accumulation_height": I(1),
            "minecraft:mob_drops": B(1),
            "minecraft:mob_explosion_drop_decay": B(1),
            "minecraft:mob_griefing": B(1),
            "minecraft:natural_health_regeneration": B(1),
            "minecraft:player_movement_check": B(1),
            "minecraft:players_nether_portal_creative_delay": I(0),
            "minecraft:players_nether_portal_default_delay": I(80),
            "minecraft:players_sleeping_percentage": I(100),
            "minecraft:projectiles_can_break_blocks": B(1),
            "minecraft:pvp": B(1),
            "minecraft:raids": B(1),
            "minecraft:random_tick_speed": I(3),
            "minecraft:reduced_debug_info": B(0),
            "minecraft:respawn_radius": I(0),
            "minecraft:send_command_feedback": B(1),
            "minecraft:show_advancement_messages": B(1),
            "minecraft:show_death_messages": B(1),
            "minecraft:spawn_mobs": B(1),
            "minecraft:spawn_monsters": B(1),
            "minecraft:spawn_patrols": B(1),
            "minecraft:spawn_phantoms": B(1),
            "minecraft:spawn_wandering_traders": B(1),
            "minecraft:spawn_wardens": B(1),
            "minecraft:spawner_blocks_work": B(1),
            "minecraft:spectators_generate_chunks": B(1),
            "minecraft:spread_vines": B(1),
            "minecraft:tnt_explodes": B(1),
            "minecraft:tnt_explosion_drop_decay": B(0),
            "minecraft:universal_anger": B(0),
            "minecraft:water_source_conversion": B(1),
        }),
    }
    write_nbt_gz(WORLD_DIR / "data" / "minecraft" / "game_rules.dat", game_rules)


# ---------------------------------------------------------------------------
# 2. Pack metadata & function tags
# ---------------------------------------------------------------------------
def build_pack_meta() -> None:
    write_json(DP_DIR / "pack.mcmeta", {
        "pack": {
            "description": "Skyblock Serie - Mapa dinamico para Minecraft 26.4.1 (giutaca123)",
            "min_format": PACK_FORMAT,
            "max_format": PACK_FORMAT,
        }
    })
    write_json(MC_TAGS_FN / "load.json", {"values": ["skyblock:load"]})
    write_json(MC_TAGS_FN / "tick.json", {"values": ["skyblock:tick"]})


# ---------------------------------------------------------------------------
# 3. Loot Tables (data/skyblock/loot_table/chests/)
# ---------------------------------------------------------------------------
def _item_entry(item_id: str, min_c: int = 1, max_c: int | None = None, weight: int = 1, functions: list[dict] | None = None) -> dict:
    funcs = list(functions or [])
    if max_c is None:
        if min_c != 1:
            funcs.append({"function": "minecraft:set_count", "count": min_c})
    else:
        funcs.append({"function": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": min_c, "max": max_c}})
    entry: dict[str, Any] = {"type": "minecraft:item", "name": item_id, "weight": weight}
    if funcs:
        entry["functions"] = funcs
    return entry


def _pool(rolls: int | dict, entries: list[dict]) -> dict:
    return {"rolls": rolls, "bonus_rolls": 0.0, "entries": entries}


def build_loot_tables() -> None:
    tables: dict[str, dict] = {
        "starter_chest": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:lava_bucket", 1)]),
                _pool(1, [_item_entry("minecraft:ice", 2)]),
                _pool(1, [_item_entry("minecraft:oak_sapling", 2)]),
                _pool(1, [_item_entry("minecraft:wheat_seeds", 4)]),
                _pool(1, [_item_entry("minecraft:bread", 3)]),
                _pool(1, [_item_entry("minecraft:torch", 2)]),
                _pool(1, [_item_entry("minecraft:bone_meal", 2)]),
            ],
        },
        "island_desert": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:cactus", 4)]),
                _pool(1, [_item_entry("minecraft:sugar_cane", 4)]),
                _pool(1, [_item_entry("minecraft:sand", 16)]),
                _pool(1, [_item_entry("minecraft:gold_ingot", 4)]),
                _pool(1, [_item_entry("minecraft:emerald", 3)]),
                _pool(1, [_item_entry("minecraft:bone", 6)]),
                _pool(1, [_item_entry("minecraft:golden_apple", 1)]),
            ],
        },
        "island_jungle": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:jungle_sapling", 3)]),
                _pool(1, [_item_entry("minecraft:cocoa_beans", 6)]),
                _pool(1, [_item_entry("minecraft:bamboo", 8)]),
                _pool(1, [_item_entry("minecraft:melon_seeds", 4)]),
                _pool(1, [_item_entry("minecraft:emerald", 4)]),
                _pool(1, [_item_entry("minecraft:lead", 2)]),
                _pool(1, [_item_entry("minecraft:iron_ingot", 6)]),
            ],
        },
        "island_snow": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:spruce_sapling", 3)]),
                _pool(1, [_item_entry("minecraft:blue_ice", 4)]),
                _pool(1, [_item_entry("minecraft:sweet_berries", 8)]),
                _pool(1, [_item_entry("minecraft:leather", 6)]),
                _pool(1, [_item_entry("minecraft:coal", 12)]),
                _pool(1, [_item_entry("minecraft:lantern", 4)]),
                _pool(1, [_item_entry("minecraft:iron_pickaxe", 1)]),
            ],
        },
        "island_swamp": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:slime_ball", 8)]),
                _pool(1, [_item_entry("minecraft:lily_pad", 6)]),
                _pool(1, [_item_entry("minecraft:red_mushroom", 4)]),
                _pool(1, [_item_entry("minecraft:brown_mushroom", 4)]),
                _pool(1, [_item_entry("minecraft:glass_bottle", 6)]),
                _pool(1, [_item_entry("minecraft:brewing_stand", 1)]),
                _pool(1, [_item_entry("minecraft:glowstone_dust", 8)]),
            ],
        },
        "island_mushroom": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:diamond", 4)]),
                _pool(1, [_item_entry("minecraft:iron_ingot", 12)]),
                _pool(1, [_item_entry("minecraft:gold_ingot", 8)]),
                _pool(1, [_item_entry("minecraft:redstone", 16)]),
                _pool(1, [_item_entry("minecraft:lapis_lazuli", 12)]),
                _pool(1, [_item_entry("minecraft:mycelium", 8)]),
                _pool(1, [_item_entry("minecraft:bowl", 4)]),
            ],
        },
        "island_end": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:ender_pearl", 4)]),
                _pool(1, [_item_entry("minecraft:obsidian", 6)]),
                _pool(1, [_item_entry("minecraft:experience_bottle", 12)]),
                _pool(1, [_item_entry("minecraft:golden_apple", 2)]),
                _pool(1, [_item_entry("minecraft:diamond", 3)]),
                _pool(1, [_item_entry("minecraft:book", 6)]),
                _pool(1, [_item_entry("minecraft:torch", 8)]),
            ],
        },
        "nether_hub": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:flint_and_steel", 1)]),
                _pool(1, [_item_entry("minecraft:gold_ingot", 8)]),
                _pool(1, [_item_entry("minecraft:cobblestone", 32)]),
                _pool(1, [_item_entry("minecraft:cooked_beef", 8)]),
                _pool(1, [_item_entry("minecraft:quartz", 12)]),
            ],
        },
        "nether_fortress": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:nether_wart", 8)]),
                _pool(1, [_item_entry("minecraft:blaze_rod", 3)]),
                _pool(1, [_item_entry("minecraft:gold_ingot", 10)]),
                _pool(1, [_item_entry("minecraft:diamond", 2)]),
                _pool(1, [_item_entry("minecraft:wither_skeleton_skull", 1)]),
                _pool(1, [_item_entry("minecraft:potion", 1, functions=[
                    {"function": "minecraft:set_potion", "id": "minecraft:fire_resistance"}
                ])]),
            ],
        },
        "nether_bastion": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:netherite_upgrade_smithing_template", 1)]),
                _pool(1, [_item_entry("minecraft:ancient_debris", 2)]),
                _pool(1, [_item_entry("minecraft:gold_block", 2)]),
                _pool(1, [_item_entry("minecraft:obsidian", 10)]),
                _pool(1, [_item_entry("minecraft:spectral_arrow", 16)]),
                _pool(1, [_item_entry("minecraft:golden_carrot", 8)]),
            ],
        },
        "supply_drop": {
            "type": "minecraft:chest",
            "pools": [
                _pool({"type": "minecraft:uniform", "min": 4, "max": 6}, [
                    _item_entry("minecraft:iron_ingot", 4, 10, 4),
                    _item_entry("minecraft:gold_ingot", 3, 8, 3),
                    _item_entry("minecraft:diamond", 1, 3, 2),
                    _item_entry("minecraft:emerald", 3, 7, 3),
                    _item_entry("minecraft:golden_apple", 1, 2, 2),
                    _item_entry("minecraft:cooked_beef", 4, 12, 4),
                    _item_entry("minecraft:experience_bottle", 6, 16, 3),
                    _item_entry("minecraft:ender_pearl", 2, 4, 2),
                    _item_entry("minecraft:oak_log", 8, 16, 3),
                    _item_entry("minecraft:bone_meal", 8, 16, 3),
                ]),
            ],
        },
        "subscriber_gift": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:golden_apple", 2)]),
                _pool(1, [_item_entry("minecraft:diamond", 3, 5)]),
                _pool(1, [_item_entry("minecraft:experience_bottle", 12)]),
                _pool(1, [_item_entry("minecraft:emerald", 8)]),
                _pool(1, [_item_entry("minecraft:firework_rocket", 16)]),
                _pool(1, [_item_entry("minecraft:cake", 1)]),
                _pool(1, [_item_entry("minecraft:name_tag", 2)]),
            ],
        },
        "secret_legacy": {
            "type": "minecraft:chest",
            "pools": [
                _pool(1, [_item_entry("minecraft:elytra", 1, functions=[
                    {
                        "function": "minecraft:set_name",
                        "name": {"text": "Alas del Vacio (giutaca123)", "color": "light_purple", "italic": False, "bold": True},
                    },
                    {
                        "function": "minecraft:set_enchantments",
                        "enchantments": {"minecraft:unbreaking": 3, "minecraft:mending": 1},
                    },
                ])]),
                _pool(1, [_item_entry("minecraft:netherite_pickaxe", 1, functions=[
                    {
                        "function": "minecraft:set_name",
                        "name": {"text": "Forjador de Islas", "color": "aqua", "italic": False, "bold": True},
                    },
                    {
                        "function": "minecraft:set_enchantments",
                        "enchantments": {"minecraft:efficiency": 4, "minecraft:fortune": 3, "minecraft:unbreaking": 3},
                    },
                ])]),
                _pool(1, [_item_entry("minecraft:firework_rocket", 64)]),
                _pool(1, [_item_entry("minecraft:totem_of_undying", 1)]),
                _pool(1, [_item_entry("minecraft:enchanted_golden_apple", 2)]),
                _pool(1, [_item_entry("minecraft:dragon_head", 1)]),
                _pool(1, [_item_entry("minecraft:diamond", 16)]),
            ],
        },
    }
    for name, table in tables.items():
        write_json(SB_LOOT / f"{name}.json", table)


# ---------------------------------------------------------------------------
# 4. Core Functions (load, tick, player_join)
# ---------------------------------------------------------------------------
def build_core() -> None:
    objectives = [
        ("sb_state", "dummy"),
        ("sb_coins", "dummy"),
        ("sb_level", "dummy"),
        ("sb_rank", "dummy"),
        ("sb_day", "dummy"),
        ("sb_last_day", "dummy"),
        ("sb_deaths", "deathCount"),
        ("sb_quests_done", "dummy"),
        ("sb_daily_id", "dummy"),
        ("sb_daily_base", "dummy"),
        ("sb_daily_prog", "dummy"),
        ("sb_daily_done", "dummy"),
        ("sb_event_timer", "dummy"),
        ("sb_event_paused", "dummy"),
        ("sb_event_active", "dummy"),
        ("sb_event_left", "dummy"),
        ("sb_trader_timer", "dummy"),
        ("sb_gold_rush", "dummy"),
        ("sb_home_cd", "dummy"),
        ("sb_hud_off", "dummy"),
        ("sb_sidebar", "dummy"),
        ("sb_rng", "dummy"),
        ("sb_tmp", "dummy"),
        ("sb_tmp2", "dummy"),
        ("sb_poll_active", "dummy"),
        ("sb_challenge_id", "dummy"),
        ("sb_challenge_t", "dummy"),
        ("sb_challenge_p", "dummy"),
        ("sb_dmg", "minecraft.custom:minecraft.damage_taken"),
        ("sb_kills", "totalKillCount"),
        ("sb_cobble", "minecraft.mined:minecraft.cobblestone"),
        ("sb_logs", "minecraft.mined:minecraft.oak_log"),
        ("sb_blaze_k", "minecraft.killed:minecraft.blaze"),
        ("sb_dragon_k", "minecraft.killed:minecraft.ender_dragon"),
        ("sb_raid_kills", "dummy"),
    ]
    for i in range(1, 13):
        objectives.append((f"sb_q{i}", "dummy"))
    for trig in ["sb_menu", "sb_shop", "sb_quest", "sb_event", "sb_home", "sb_hud", "sb_book"]:
        objectives.append((trig, "trigger"))

    load_lines = [
        "# Skyblock Serie - Load Initialization (Minecraft 26.4.1)",
    ]
    for name, crit in objectives:
        load_lines.append(f"scoreboard objectives add {name} {crit}")

    # Styled sidebar objective
    load_lines += [
        'scoreboard objectives modify sb_sidebar displayname {"text":"Skyblock Serie","color":"gold","bold":true}',
        "scoreboard objectives setdisplay sidebar sb_sidebar",
        # Reset legacy holder names once on load and define readable display names
        "scoreboard players reset * sb_sidebar",
        'scoreboard players display name Dia sb_sidebar {"text":"Dia","color":"yellow"}',
        'scoreboard players display name SkyCoins sb_sidebar {"text":"SkyCoins","color":"gold"}',
        'scoreboard players display name Nivel_Isla sb_sidebar {"text":"Nivel Isla","color":"aqua"}',
        'scoreboard players display name Misiones sb_sidebar {"text":"Misiones","color":"green"}',
        'scoreboard players display name Muertes sb_sidebar {"text":"Muertes","color":"red"}',
        'scoreboard players display name Evento_min sb_sidebar {"text":"Prox. Evento (min)","color":"light_purple"}',
        # Rank teams with colored prefixes
        "team add sb_r0",
        'team modify sb_r0 prefix {"text":"[Novato] ","color":"gray"}',
        "team modify sb_r0 color gray",
        "team add sb_r1",
        'team modify sb_r1 prefix {"text":"[Colono] ","color":"green"}',
        "team modify sb_r1 color green",
        "team add sb_r2",
        'team modify sb_r2 prefix {"text":"[Arquitecto] ","color":"aqua"}',
        "team modify sb_r2 color aqua",
        "team add sb_r3",
        'team modify sb_r3 prefix {"text":"[Conquistador] ","color":"light_purple"}',
        "team modify sb_r3 color light_purple",
        "team add sb_r4",
        'team modify sb_r4 prefix {"text":"[Leyenda] ","color":"gold","bold":true}',
        "team modify sb_r4 color gold",
        # Bossbar for dynamic events & challenges
        'bossbar add skyblock:event_bar {"text":"Evento","color":"yellow"}',
        "bossbar set skyblock:event_bar visible false",
        "bossbar set skyblock:event_bar max 100",
        "bossbar set skyblock:event_bar value 0",
        "bossbar set skyblock:event_bar players @a",
        # Defaults (only set once)
        "execute unless score #rng_init sb_state matches 1 run scoreboard players set #seed sb_rng 1357911",
        "execute unless score #rng_init sb_state matches 1 run scoreboard players set #rng_init sb_state 1",
        "execute unless score #paused sb_event_paused matches 0..1 run scoreboard players set #paused sb_event_paused 0",
        "execute unless score #timer sb_event_timer matches 1.. run scoreboard players set #timer sb_event_timer 19200",
        "execute unless score #daily sb_daily_id matches 1..4 run scoreboard players set #daily sb_daily_id 1",
        # Normalize day counter from gametime (Horizon 26.4.1 `time query day` returns ticks)
        "function skyblock:util/update_day",
        "execute unless score #last_day sb_last_day matches 1.. run scoreboard players operation #last_day sb_last_day = #day sb_day",
        "execute if score #last_day sb_last_day > #day sb_day run scoreboard players operation #last_day sb_last_day = #day sb_day",
        # One-time migration for daily quest baseline tracking
        "execute unless score #daily_v2 sb_state matches 1 run scoreboard players set #daily_v2 sb_state 1",
        "execute unless score #daily_v2 sb_state matches 2 as @a run function skyblock:quests/daily_snapshot",
        "scoreboard players set #daily_v2 sb_state 2",
        # Ensure world islands are created once
        "function skyblock:world/ensure_init",
    ]
    write_mcfunction("load", load_lines)

    write_mcfunction("tick", [
        "# Skyblock Serie - Main Tick Loop",
        # Enable and process triggers every tick for instant UI feedback
        "function skyblock:ui/trigger_router",
        # First-time player setup
        "execute as @a[tag=!sb_joined] at @s run function skyblock:player_join",
        # Cooldown ticks
        "execute as @a[scores={sb_home_cd=1..}] run scoreboard players remove @s sb_home_cd 1",
        # Gold Rush countdown
        "execute if score #gold sb_gold_rush matches 1.. run function skyblock:events/gold_rush_tick",
        # Epic Trader despawn countdown
        "execute if score #trader sb_trader_timer matches 1.. run function skyblock:events/trader_tick",
        # Mini-raid boss check
        "execute if score #raid_alive sb_state matches 1 run function skyblock:events/raid_tick",
        # Express challenge tick
        "execute if score #cid sb_challenge_id matches 1.. run function skyblock:series/challenge_tick",
        # Event auto-scheduler
        "function skyblock:events/scheduler",
        # 1-second loop (every 20 ticks)
        "scoreboard players add #sec_tick sb_state 1",
        "execute if score #sec_tick sb_state matches 20.. run function skyblock:tick_second",
    ])

    write_mcfunction("tick_second", [
        "scoreboard players set #sec_tick sb_state 0",
        # Update real Minecraft day counter from gametime (24000 ticks/day)
        "function skyblock:util/update_day",
        "execute if score #day sb_day > #last_day sb_last_day run function skyblock:quests/daily_rotate",
        # Keep bossbar synced to all online players
        "bossbar set skyblock:event_bar players @a",
        # Belt-and-suspenders Nether hub verification
        "execute if entity @a[nbt={Dimension:\"minecraft:the_nether\"}] in minecraft:the_nether unless block 0 60 0 minecraft:bedrock run function skyblock:world/build_nether_islands",
        # Update quests, ranks, daily progress, secret discovery, and sidebar HUD
        "execute as @a at @s run function skyblock:quests/check_progress",
        "execute as @a at @s run function skyblock:world/secret_check",
        "function skyblock:ui/sidebar_update",
    ])

    write_mcfunction("player_join", [
        "# First-time player setup",
        "tag @s add sb_joined",
        "teleport @s 0.5 65.5 0.5 0 0",
        "spawnpoint @s 0 65 0",
        "scoreboard players set @s sb_coins 100",
        "scoreboard players set @s sb_level 1",
        "scoreboard players set @s sb_rank 0",
        "scoreboard players set @s sb_quests_done 0",
        "scoreboard players set @s sb_home_cd 0",
        "scoreboard players set @s sb_hud_off 0",
        "scoreboard players set @s sb_daily_prog 0",
        "scoreboard players set @s sb_daily_done 0",
        *[f"scoreboard players set @s sb_q{i} 0" for i in range(1, 13)],
        "function skyblock:quests/daily_snapshot",
        "team join sb_r0 @s",
        "function skyblock:ui/give_guide_book",
        'title @s times 10 70 20',
        'title @s title {"text":"Skyblock Serie","color":"gold","bold":true}',
        'title @s subtitle {"text":"Edicion Especial · giutaca123","color":"aqua"}',
        'playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.8 1.2',
        'tellraw @s [{"text":"\\n========================================\\n","color":"dark_gray"},{"text":"  BIENVENIDO A ","color":"yellow","bold":true},{"text":"SKYBLOCK SERIE\\n","color":"gold","bold":true},{"text":"  Supervivencia clasica + dinamicas de servidor\\n","color":"gray"},{"text":"  Usa tu ","color":"white"},{"text":"[Libro Guia]","color":"aqua","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_menu"},"hover_event":{"action":"show_text","value":{"text":"Click para abrir el Menu Principal","color":"yellow"}}},{"text":" o escribe /trigger sb_menu\\n","color":"white"},{"text":"  Regalo inicial: ","color":"gray"},{"text":"+100 SkyCoins\\n","color":"gold"},{"text":"========================================","color":"dark_gray"}]',
    ])

    write_mcfunction("util/update_day", [
        "# Compute real day number from total gametime (24000 ticks per day, starting at Day 1)",
        "execute store result score #gt sb_tmp run time query gametime",
        "scoreboard players set #div24000 sb_tmp2 24000",
        "scoreboard players operation #day sb_day = #gt sb_tmp",
        "scoreboard players operation #day sb_day /= #div24000 sb_tmp2",
        "scoreboard players add #day sb_day 1",
    ])

    write_mcfunction("util/next_rng", [
        "# Simple deterministic LCG PRNG -> #out sb_rng in [0, 32767]",
        "scoreboard players set #a sb_rng 11035",
        "scoreboard players set #c sb_rng 12345",
        "scoreboard players set #m sb_rng 32768",
        "scoreboard players operation #seed sb_rng *= #a sb_rng",
        "scoreboard players operation #seed sb_rng += #c sb_rng",
        "scoreboard players operation #seed sb_rng %= #m sb_rng",
        "execute if score #seed sb_rng matches ..-1 run scoreboard players operation #seed sb_rng += #m sb_rng",
        "scoreboard players operation #out sb_rng = #seed sb_rng",
    ])


# ---------------------------------------------------------------------------
# 5. World & Islands (Overworld + Secret Island + Nether Skyblock)
# ---------------------------------------------------------------------------
def build_world_functions() -> None:
    write_mcfunction("world/ensure_init", [
        "execute if score #world_init sb_state matches 1 run return 0",
        "scoreboard players set #world_init sb_state 1",
        "function skyblock:world/build_starter_island",
        # Pre-load island chunks temporarily so distant islands build cleanly
        "execute in minecraft:overworld run forceload add 48 -16 72 16",
        "execute in minecraft:overworld run forceload add -72 16 -48 40",
        "execute in minecraft:overworld run forceload add -16 -80 16 -48",
        "execute in minecraft:overworld run forceload add -72 -72 -40 -40",
        "execute in minecraft:overworld run forceload add 40 40 72 72",
        "execute in minecraft:overworld run forceload add -16 90 16 120",
        "execute in minecraft:overworld run forceload add 130 -150 160 -120",
        "execute in minecraft:the_nether run forceload add -64 -32 64 72",
        "schedule function skyblock:world/build_far_islands 40t",
    ])

    write_mcfunction("world/build_far_islands", [
        "function skyblock:world/build_overworld_islands",
        "function skyblock:world/build_secret_island",
        "function skyblock:world/build_nether_islands",
        "schedule function skyblock:world/cleanup_forceload 20t",
    ])

    write_mcfunction("world/cleanup_forceload", [
        "execute in minecraft:overworld run forceload remove all",
        "execute in minecraft:the_nether run forceload remove all",
    ])

    write_mcfunction("world/build_starter_island", [
        "# Starter Island at (0, 64, 0) - Classic Expanded Skyblock",
        "execute in minecraft:overworld run fill -3 64 -3 3 64 3 minecraft:grass_block",
        "execute in minecraft:overworld run fill -3 63 -3 3 63 3 minecraft:dirt",
        "execute in minecraft:overworld run fill -2 62 -2 2 62 2 minecraft:stone",
        "execute in minecraft:overworld run fill -1 61 -1 1 61 1 minecraft:cobblestone",
        "execute in minecraft:overworld run setblock 0 60 0 minecraft:bedrock",
        # Classic oak tree at (-2, 65, -2)
        "execute in minecraft:overworld run fill -2 65 -2 -2 69 -2 minecraft:oak_log",
        "execute in minecraft:overworld run fill -4 68 -4 0 69 0 minecraft:oak_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run fill -3 70 -3 -1 70 -1 minecraft:oak_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run setblock -2 71 -2 minecraft:oak_leaves[persistent=false]",
        # Starter Chest facing west
        'execute in minecraft:overworld run setblock 2 65 0 minecraft:chest[facing=west]{LootTable:"skyblock:chests/starter_chest"}',
        # Decorative flowers & lantern
        "execute in minecraft:overworld run setblock 0 65 2 minecraft:oxeye_daisy",
        "execute in minecraft:overworld run setblock 2 65 2 minecraft:torch",
        # Guarantee exact world spawn on grass block
        "execute in minecraft:overworld run setworldspawn 0 65 0",
    ])

    ow_lines = [
        "# 6 Thematic Overworld Floating Islands",
        # 1. Desert Island (60, 64, 0)
        "execute in minecraft:overworld run fillbiome 50 54 -10 70 84 10 minecraft:desert",
        "execute in minecraft:overworld run fill 56 64 -4 64 64 4 minecraft:sand",
        "execute in minecraft:overworld run fill 56 62 -4 64 63 4 minecraft:sandstone",
        "execute in minecraft:overworld run fill 58 60 -2 62 61 2 minecraft:sandstone",
        "execute in minecraft:overworld run setblock 60 59 0 minecraft:bedrock",
        "execute in minecraft:overworld run setblock 58 65 -2 minecraft:cactus",
        "execute in minecraft:overworld run setblock 58 66 -2 minecraft:cactus",
        "execute in minecraft:overworld run setblock 58 67 -2 minecraft:cactus",
        "execute in minecraft:overworld run setblock 62 64 2 minecraft:water",
        "execute in minecraft:overworld run setblock 63 65 2 minecraft:sugar_cane",
        "execute in minecraft:overworld run setblock 63 66 2 minecraft:sugar_cane",
        # Mini desert pyramid arch
        "execute in minecraft:overworld run fill 59 65 -3 61 65 -1 minecraft:chiseled_sandstone",
        "execute in minecraft:overworld run setblock 60 66 -2 minecraft:cut_sandstone",
        'execute in minecraft:overworld run setblock 60 65 0 minecraft:chest[facing=west]{LootTable:"skyblock:chests/island_desert"}',

        # 2. Jungle Island (-60, 68, 25)
        "execute in minecraft:overworld run fillbiome -70 58 15 -50 92 35 minecraft:jungle",
        "execute in minecraft:overworld run fill -64 68 21 -56 68 29 minecraft:grass_block",
        "execute in minecraft:overworld run fill -64 66 21 -56 67 29 minecraft:dirt",
        "execute in minecraft:overworld run fill -62 64 23 -58 65 27 minecraft:stone",
        "execute in minecraft:overworld run setblock -60 63 25 minecraft:bedrock",
        # Jungle tree with cocoa & vines
        "execute in minecraft:overworld run fill -61 69 24 -61 75 24 minecraft:jungle_log",
        "execute in minecraft:overworld run fill -63 74 22 -59 75 26 minecraft:jungle_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run fill -62 76 23 -60 76 25 minecraft:jungle_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run setblock -60 71 24 minecraft:cocoa[age=2,facing=west]",
        "execute in minecraft:overworld run setblock -63 69 27 minecraft:bamboo",
        "execute in minecraft:overworld run setblock -63 70 27 minecraft:bamboo",
        "execute in minecraft:overworld run setblock -57 69 27 minecraft:melon",
        'execute in minecraft:overworld run setblock -58 69 23 minecraft:chest[facing=east]{LootTable:"skyblock:chests/island_jungle"}',

        # 3. Snowy Taiga Island (0, 72, -65)
        "execute in minecraft:overworld run fillbiome -10 62 -75 10 95 -55 minecraft:snowy_taiga",
        "execute in minecraft:overworld run fill -4 72 -69 4 72 -61 minecraft:snow_block",
        "execute in minecraft:overworld run fill -4 70 -69 4 71 -61 minecraft:dirt",
        "execute in minecraft:overworld run fill -2 68 -67 2 69 -63 minecraft:stone",
        "execute in minecraft:overworld run fill -1 71 -63 1 71 -62 minecraft:blue_ice",
        "execute in minecraft:overworld run setblock 0 67 -65 minecraft:bedrock",
        # Spruce tree
        "execute in minecraft:overworld run fill -2 73 -67 -2 78 -67 minecraft:spruce_log",
        "execute in minecraft:overworld run fill -4 75 -69 0 75 -65 minecraft:spruce_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run fill -3 77 -68 -1 77 -66 minecraft:spruce_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run setblock -2 79 -67 minecraft:spruce_leaves[persistent=false]",
        # Snow shelter + berry bush + lantern
        "execute in minecraft:overworld run setblock 2 73 -63 minecraft:sweet_berry_bush[age=3]",
        "execute in minecraft:overworld run setblock 2 73 -67 minecraft:spruce_fence",
        "execute in minecraft:overworld run setblock 2 74 -67 minecraft:lantern",
        'execute in minecraft:overworld run setblock 0 73 -65 minecraft:chest[facing=south]{LootTable:"skyblock:chests/island_snow"}',

        # 4. Swamp Island (-55, 62, -55)
        "execute in minecraft:overworld run fillbiome -65 52 -65 -45 84 -45 minecraft:swamp",
        "execute in minecraft:overworld run fill -59 62 -59 -51 62 -51 minecraft:mud",
        "execute in minecraft:overworld run fill -59 60 -59 -51 61 -51 minecraft:dirt",
        "execute in minecraft:overworld run fill -57 58 -57 -53 59 -53 minecraft:stone",
        "execute in minecraft:overworld run fill -54 62 -56 -52 62 -54 minecraft:water",
        "execute in minecraft:overworld run setblock -53 63 -55 minecraft:lily_pad",
        "execute in minecraft:overworld run setblock -55 57 -55 minecraft:bedrock",
        "execute in minecraft:overworld run fill -57 63 -57 -57 67 -57 minecraft:oak_log",
        "execute in minecraft:overworld run fill -59 66 -59 -55 67 -55 minecraft:oak_leaves[persistent=false] replace minecraft:air",
        "execute in minecraft:overworld run setblock -55 63 -53 minecraft:cauldron",
        "execute in minecraft:overworld run setblock -58 63 -53 minecraft:slime_block",
        "execute in minecraft:overworld run setblock -56 63 -58 minecraft:red_mushroom",
        'execute in minecraft:overworld run setblock -55 63 -55 minecraft:chest[facing=south]{LootTable:"skyblock:chests/island_swamp"}',

        # 5. Mushroom & Mining Island (55, 60, 55)
        "execute in minecraft:overworld run fillbiome 45 50 45 65 82 65 minecraft:mushroom_fields",
        "execute in minecraft:overworld run fill 51 60 51 59 60 59 minecraft:mycelium",
        "execute in minecraft:overworld run fill 51 57 51 59 59 59 minecraft:stone",
        "execute in minecraft:overworld run fill 53 55 53 57 56 57 minecraft:deepslate",
        "execute in minecraft:overworld run setblock 55 54 55 minecraft:bedrock",
        # Ore core inside the island
        "execute in minecraft:overworld run setblock 54 58 54 minecraft:coal_ore",
        "execute in minecraft:overworld run setblock 56 58 54 minecraft:iron_ore",
        "execute in minecraft:overworld run setblock 54 58 56 minecraft:copper_ore",
        "execute in minecraft:overworld run setblock 56 58 56 minecraft:gold_ore",
        "execute in minecraft:overworld run setblock 55 57 55 minecraft:redstone_ore",
        "execute in minecraft:overworld run setblock 55 56 55 minecraft:deepslate_diamond_ore",
        # Giant mushroom cap
        "execute in minecraft:overworld run fill 53 61 53 53 64 53 minecraft:mushroom_stem",
        "execute in minecraft:overworld run fill 51 64 51 55 65 55 minecraft:red_mushroom_block",
        "execute in minecraft:overworld run setblock 57 61 57 minecraft:brown_mushroom",
        'execute in minecraft:overworld run setblock 55 61 55 minecraft:chest[facing=north]{LootTable:"skyblock:chests/island_mushroom"}',
        "execute in minecraft:overworld unless entity @e[type=minecraft:mooshroom,tag=sb_island_mob] run summon minecraft:mooshroom 56 61 53 {Tags:[\"sb_island_mob\"]}",
        "execute in minecraft:overworld unless entity @e[type=minecraft:mooshroom,x=52,y=61,z=57,distance=..8] run summon minecraft:mooshroom 53 61 57 {Tags:[\"sb_island_mob\"]}",

        # 6. End Sanctuary Island (0, 76, 105)
        "execute in minecraft:overworld run fillbiome -10 66 95 10 96 115 minecraft:stony_peaks",
        "execute in minecraft:overworld run fill -5 76 100 5 76 110 minecraft:stone_bricks",
        "execute in minecraft:overworld run fill -5 74 100 5 75 110 minecraft:deepslate_bricks",
        "execute in minecraft:overworld run fill -3 72 102 3 73 108 minecraft:cobbled_deepslate",
        "execute in minecraft:overworld run setblock 0 71 105 minecraft:bedrock",
        # Pillar corners + bookshelves
        "execute in minecraft:overworld run fill -5 77 100 -5 80 100 minecraft:chiseled_stone_bricks",
        "execute in minecraft:overworld run fill 5 77 100 5 80 100 minecraft:chiseled_stone_bricks",
        "execute in minecraft:overworld run fill -5 77 110 -5 80 110 minecraft:chiseled_stone_bricks",
        "execute in minecraft:overworld run fill 5 77 110 5 80 110 minecraft:chiseled_stone_bricks",
        "execute in minecraft:overworld run setblock -5 81 100 minecraft:soul_lantern",
        "execute in minecraft:overworld run setblock 5 81 100 minecraft:soul_lantern",
        "execute in minecraft:overworld run setblock -5 81 110 minecraft:soul_lantern",
        "execute in minecraft:overworld run setblock 5 81 110 minecraft:soul_lantern",
        "execute in minecraft:overworld run fill -2 77 109 2 77 109 minecraft:bookshelf",
        # 12 End Portal Frames oriented inward around center (0, 77, 105)
        "execute in minecraft:overworld run setblock -1 77 103 minecraft:end_portal_frame[facing=south,eye=false]",
        "execute in minecraft:overworld run setblock 0 77 103 minecraft:end_portal_frame[facing=south,eye=false]",
        "execute in minecraft:overworld run setblock 1 77 103 minecraft:end_portal_frame[facing=south,eye=false]",
        "execute in minecraft:overworld run setblock -1 77 107 minecraft:end_portal_frame[facing=north,eye=false]",
        "execute in minecraft:overworld run setblock 0 77 107 minecraft:end_portal_frame[facing=north,eye=false]",
        "execute in minecraft:overworld run setblock 1 77 107 minecraft:end_portal_frame[facing=north,eye=false]",
        "execute in minecraft:overworld run setblock -2 77 104 minecraft:end_portal_frame[facing=east,eye=false]",
        "execute in minecraft:overworld run setblock -2 77 105 minecraft:end_portal_frame[facing=east,eye=false]",
        "execute in minecraft:overworld run setblock -2 77 106 minecraft:end_portal_frame[facing=east,eye=false]",
        "execute in minecraft:overworld run setblock 2 77 104 minecraft:end_portal_frame[facing=west,eye=false]",
        "execute in minecraft:overworld run setblock 2 77 105 minecraft:end_portal_frame[facing=west,eye=false]",
        "execute in minecraft:overworld run setblock 2 77 106 minecraft:end_portal_frame[facing=west,eye=false]",
        'execute in minecraft:overworld run setblock 0 77 101 minecraft:chest[facing=north]{LootTable:"skyblock:chests/island_end"}',
    ]
    write_mcfunction("world/build_overworld_islands", ow_lines)

    # Secret Island (KEEP SECRET in user-facing summaries!)
    secret_lines = [
        "# Hidden Sanctuary Island",
        "execute in minecraft:overworld run fillbiome 133 82 -147 157 116 -123 minecraft:cherry_grove",
        "execute in minecraft:overworld run fill 139 95 -141 151 95 -129 minecraft:quartz_bricks",
        "execute in minecraft:overworld run fill 141 94 -139 149 94 -131 minecraft:crying_obsidian",
        "execute in minecraft:overworld run fill 143 93 -137 147 93 -133 minecraft:amethyst_block",
        "execute in minecraft:overworld run setblock 145 92 -135 minecraft:bedrock",
        # Powered Beacon Altar
        "execute in minecraft:overworld run fill 144 95 -136 146 95 -134 minecraft:diamond_block",
        "execute in minecraft:overworld run setblock 145 96 -135 minecraft:beacon",
        "execute in minecraft:overworld run setblock 145 97 -135 minecraft:magenta_stained_glass",
        # Glowing corners & quartz pillars
        "execute in minecraft:overworld run fill 139 96 -141 139 100 -141 minecraft:quartz_pillar",
        "execute in minecraft:overworld run fill 151 96 -141 151 100 -141 minecraft:quartz_pillar",
        "execute in minecraft:overworld run fill 139 96 -129 139 100 -129 minecraft:quartz_pillar",
        "execute in minecraft:overworld run fill 151 96 -129 151 100 -129 minecraft:quartz_pillar",
        "execute in minecraft:overworld run setblock 139 101 -141 minecraft:sea_lantern",
        "execute in minecraft:overworld run setblock 151 101 -141 minecraft:sea_lantern",
        "execute in minecraft:overworld run setblock 139 101 -129 minecraft:sea_lantern",
        "execute in minecraft:overworld run setblock 151 101 -129 minecraft:sea_lantern",
        # Cherry tree on the side
        "execute in minecraft:overworld run fill 141 96 -139 141 100 -139 minecraft:cherry_log",
        "execute in minecraft:overworld run fill 139 100 -141 143 102 -137 minecraft:cherry_leaves[persistent=false] replace minecraft:air",
        # Amethyst clusters
        "execute in minecraft:overworld run setblock 149 96 -139 minecraft:amethyst_cluster[facing=up]",
        "execute in minecraft:overworld run setblock 149 96 -131 minecraft:amethyst_cluster[facing=up]",
        "execute in minecraft:overworld run setblock 141 96 -131 minecraft:amethyst_cluster[facing=up]",
        # Legacy reward chest
        'execute in minecraft:overworld run setblock 145 96 -132 minecraft:chest[facing=north]{LootTable:"skyblock:chests/secret_legacy"}',
    ]
    write_mcfunction("world/build_secret_island", secret_lines)

    write_mcfunction("world/secret_check", [
        "execute as @s[x=145,y=96,z=-135,distance=..15,tag=!sb_secret_found] run function skyblock:world/secret_reward",
    ])

    write_mcfunction("world/secret_reward", [
        "tag @s add sb_secret_found",
        "scoreboard players add @s sb_coins 1000",
        "scoreboard players add @s sb_level 3",
        "advancement grant @s only skyblock:secret_island",
        "title @s times 15 90 25",
        'title @s title {"text":"SECRETO DESCUBIERTO","color":"light_purple","bold":true}',
        'title @s subtitle {"text":"El Legado de giutaca123","color":"gold"}',
        "playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1",
        "summon minecraft:firework_rocket 145 98 -135 {LifeTime:22,FireworksItem:{id:\"minecraft:firework_rocket\",count:1,components:{\"minecraft:fireworks\":{flight_duration:1,explosions:[{shape:\"large_ball\",has_twinkle:1b,colors:[I;16711935,16766720],fade_colors:[I;65535]}]}}}}",
        'tellraw @s [{"text":"\\n[SECRETO] ","color":"light_purple","bold":true},{"text":"Encontraste el Santuario Oculto de ","color":"white"},{"text":"giutaca123","color":"gold","bold":true},{"text":"! (+1000 SkyCoins, +3 Nivel de Isla y un cofre legendario).\\n","color":"green"}]',
        'give @s minecraft:written_book[minecraft:written_book_content={title:"Pergamino del Legado",author:"giutaca123",pages:[[{text:"EL LEGADO SECRETO\\n\\n",bold:true,color:"dark_purple"},{text:"Felicidades por llegar mas alla del horizonte, "},{text:"giutaca123",bold:true,color:"gold"},{text:" y comunidad.\\n\\nMuy pocos encuentran este santuario flotante. Que estas reliquias iluminen el resto de la serie!"}]]}] 1',
    ])

    nether_lines = [
        "# 4 Floating Nether Skyblock Islands",
        # 1. Nether Hub (0, 64, 0) with pre-lit portal
        "execute in minecraft:the_nether run fill -4 64 -4 4 64 4 minecraft:netherrack",
        "execute in minecraft:the_nether run fill -3 62 -3 3 63 3 minecraft:netherrack",
        "execute in minecraft:the_nether run fill -2 61 -2 2 61 2 minecraft:basalt",
        "execute in minecraft:the_nether run setblock 0 60 0 minecraft:bedrock",
        "execute in minecraft:the_nether run setblock -3 64 -3 minecraft:glowstone",
        "execute in minecraft:the_nether run setblock 3 64 -3 minecraft:nether_quartz_ore",
        "execute in minecraft:the_nether run setblock 3 64 3 minecraft:nether_gold_ore",
        # Pre-built lit Nether portal frame at Z=0
        "execute in minecraft:the_nether run fill -1 65 0 2 69 0 minecraft:obsidian",
        "execute in minecraft:the_nether run fill 0 66 0 1 68 0 minecraft:nether_portal[axis=x]",
        'execute in minecraft:the_nether run setblock -3 65 2 minecraft:chest[facing=east]{LootTable:"skyblock:chests/nether_hub"}',

        # 2. Crimson & Warped Island (45, 66, 0)
        "execute in minecraft:the_nether run fillbiome 36 56 -10 45 86 10 minecraft:crimson_forest",
        "execute in minecraft:the_nether run fillbiome 46 56 -10 54 86 10 minecraft:warped_forest",
        "execute in minecraft:the_nether run fill 40 66 -5 45 66 5 minecraft:crimson_nylium",
        "execute in minecraft:the_nether run fill 46 66 -5 50 66 5 minecraft:warped_nylium",
        "execute in minecraft:the_nether run fill 40 64 -5 50 65 5 minecraft:netherrack",
        "execute in minecraft:the_nether run setblock 45 63 0 minecraft:bedrock",
        "execute in minecraft:the_nether run fill 42 67 -2 42 71 -2 minecraft:crimson_stem",
        "execute in minecraft:the_nether run fill 41 70 -3 43 72 -1 minecraft:nether_wart_block replace minecraft:air",
        "execute in minecraft:the_nether run setblock 42 70 -1 minecraft:shroomlight",
        "execute in minecraft:the_nether run fill 48 67 2 48 71 2 minecraft:warped_stem",
        "execute in minecraft:the_nether run fill 47 70 1 49 72 3 minecraft:warped_wart_block replace minecraft:air",
        "execute in minecraft:the_nether run setblock 48 70 1 minecraft:shroomlight",

        # 3. Nether Fortress Island (-50, 68, -20)
        "execute in minecraft:the_nether run fill -56 68 -26 -44 68 -14 minecraft:nether_bricks",
        "execute in minecraft:the_nether run fill -55 66 -25 -45 67 -15 minecraft:nether_bricks",
        "execute in minecraft:the_nether run setblock -50 65 -20 minecraft:bedrock",
        "execute in minecraft:the_nether run fill -56 69 -26 -44 69 -26 minecraft:nether_brick_fence",
        "execute in minecraft:the_nether run fill -56 69 -14 -44 69 -14 minecraft:nether_brick_fence",
        "execute in minecraft:the_nether run fill -54 68 -24 -52 68 -22 minecraft:soul_sand",
        "execute in minecraft:the_nether run fill -54 69 -24 -52 69 -22 minecraft:nether_wart[age=3]",
        'execute in minecraft:the_nether run setblock -50 69 -20 minecraft:spawner{SpawnData:{entity:{id:"minecraft:blaze"}},SpawnPotentials:[{weight:1,data:{entity:{id:"minecraft:blaze"}}}]}',
        'execute in minecraft:the_nether run setblock -46 69 -18 minecraft:chest[facing=west]{LootTable:"skyblock:chests/nether_fortress"}',

        # 4. Bastion Island (0, 70, 55)
        "execute in minecraft:the_nether run fill -5 70 50 5 70 60 minecraft:polished_blackstone_bricks",
        "execute in minecraft:the_nether run fill -4 68 51 4 69 59 minecraft:blackstone",
        "execute in minecraft:the_nether run setblock 0 67 55 minecraft:bedrock",
        "execute in minecraft:the_nether run setblock -3 70 52 minecraft:gilded_blackstone",
        "execute in minecraft:the_nether run setblock 3 70 58 minecraft:gilded_blackstone",
        "execute in minecraft:the_nether run setblock 0 69 55 minecraft:gold_block",
        "execute in minecraft:the_nether run setblock -1 69 55 minecraft:gold_block",
        "execute in minecraft:the_nether run setblock 1 69 55 minecraft:ancient_debris",
        "execute in minecraft:the_nether run setblock 0 69 56 minecraft:ancient_debris",
        "execute in minecraft:the_nether run fill -5 71 50 -5 74 50 minecraft:blackstone_wall",
        "execute in minecraft:the_nether run fill 5 71 50 5 74 50 minecraft:blackstone_wall",
        "execute in minecraft:the_nether run fill -5 71 60 -5 74 60 minecraft:blackstone_wall",
        "execute in minecraft:the_nether run fill 5 71 60 5 74 60 minecraft:blackstone_wall",
        'execute in minecraft:the_nether run setblock 0 71 58 minecraft:chest[facing=north]{LootTable:"skyblock:chests/nether_bastion"}',
    ]
    write_mcfunction("world/build_nether_islands", nether_lines)


# ---------------------------------------------------------------------------
# 6. Interactive UI (Guide Book, Chat Menus, Sidebar HUD, Trigger Router)
# ---------------------------------------------------------------------------
def build_ui() -> None:
    book_snbt = (
        'give @s minecraft:written_book[minecraft:written_book_content={'
        'title:"Guia Skyblock Serie",author:"giutaca123",pages:['
        # Page 1 - Main Menu
        '['
        '{text:"SKYBLOCK SERIE\\n",bold:true,color:"gold"},'
        '{text:"Edicion Especial\\n\\n",italic:true,color:"dark_gray"},'
        '{text:"[Tienda]\\n",bold:true,color:"dark_green",click_event:{action:"run_command",command:"/trigger sb_shop"},hover_event:{action:"show_text",value:{text:"Comprar y vender recursos",color:"green"}}},'
        '{text:"[Misiones y Rangos]\\n",bold:true,color:"blue",click_event:{action:"run_command",command:"/trigger sb_quest"},hover_event:{action:"show_text",value:{text:"Ver misiones y reto diario",color:"aqua"}}},'
        '{text:"[Panel de Serie]\\n",bold:true,color:"dark_purple",click_event:{action:"run_command",command:"/trigger sb_event"},hover_event:{action:"show_text",value:{text:"Eventos y dinamica audiencia",color:"light_purple"}}},'
        '{text:"[Ir a Isla (/home)]\\n",bold:true,color:"gold",click_event:{action:"run_command",command:"/trigger sb_home"},hover_event:{action:"show_text",value:{text:"Teletransporte seguro (cooldown 30s)",color:"yellow"}}},'
        '{text:"[Mapa de Islas]\\n",bold:true,color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_menu set 2"},hover_event:{action:"show_text",value:{text:"Ver ubicacion de islas",color:"aqua"}}},'
        '{text:"[Alternar HUD]",bold:true,color:"gray",click_event:{action:"run_command",command:"/trigger sb_hud"},hover_event:{action:"show_text",value:{text:"Mostrar u ocultar el panel lateral",color:"white"}}}'
        '],'
        # Page 2 - Quick Shop
        '['
        '{text:"TIENDA RAPIDA\\n\\n",bold:true,color:"dark_green"},'
        '{text:"[Vender Recursos]\\n",color:"gold",click_event:{action:"run_command",command:"/trigger sb_shop set 2"}},'
        '{text:"[Comprar Basicos]\\n",color:"blue",click_event:{action:"run_command",command:"/trigger sb_shop set 3"}},'
        '{text:"[Mobs y Granjas]\\n",color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_shop set 4"}},'
        '{text:"[Especiales]\\n\\n",color:"dark_purple",click_event:{action:"run_command",command:"/trigger sb_shop set 5"}},'
        '{text:"Tip: durante Fiebre de Oro ganas +50% extra al vender!",italic:true,color:"dark_gray"}'
        '],'
        # Page 3 - Quests & Daily
        '['
        '{text:"MISIONES Y RANGOS\\n\\n",bold:true,color:"blue"},'
        '{text:"Completa 12 misiones para subir de [Novato] a [Leyenda].\\n\\n",color:"black"},'
        '{text:"[Ver 12 Misiones]\\n",bold:true,color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_quest"}},'
        '{text:"[Reclamar Reto Diario]\\n\\n",bold:true,color:"dark_green",click_event:{action:"run_command",command:"/trigger sb_quest set 30"}},'
        '{text:"Abre Logros (L) para ver la pestana Skyblock Serie.",italic:true,color:"dark_gray"}'
        '],'
        # Page 4 - Creator / Audience Panel
        '['
        '{text:"PANEL DE SERIE\\n\\n",bold:true,color:"dark_purple"},'
        '{text:"[Supply Drop]\\n",color:"gold",click_event:{action:"run_command",command:"/trigger sb_event set 11"}},'
        '{text:"[Mercader Epico]\\n",color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_event set 12"}},'
        '{text:"[Mini-Invasion]\\n",color:"dark_red",click_event:{action:"run_command",command:"/trigger sb_event set 13"}},'
        '{text:"[Fiebre de Oro]\\n",color:"gold",click_event:{action:"run_command",command:"/trigger sb_event set 14"}},'
        '{text:"[Ruleta Destino]\\n",color:"blue",click_event:{action:"run_command",command:"/trigger sb_event set 15"}},'
        '{text:"[Regalo Suscriptor]\\n",color:"dark_green",click_event:{action:"run_command",command:"/trigger sb_event set 16"}},'
        '{text:"[Reto Express]\\n",color:"dark_purple",click_event:{action:"run_command",command:"/trigger sb_event set 17"}},'
        '{text:"[Troll Seguro]\\n",color:"red",click_event:{action:"run_command",command:"/trigger sb_event set 18"}},'
        '{text:"[Encuesta A vs B]\\n",color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_event set 19"}},'
        '{text:"[Pausar/Reanudar Auto]",color:"gray",click_event:{action:"run_command",command:"/trigger sb_event set 20"}}'
        '],'
        # Page 5 - Guide & Mystery Riddle (NO coordinates for secret!)
        '['
        '{text:"REGLAS Y MISTERIO\\n\\n",bold:true,color:"dark_red"},'
        '{text:"• Supervivencia clasica\\n• Sin guardar inventario\\n• Reapareces en isla\\n• /trigger sb_book recupera esta guia\\n\\n",color:"black"},'
        '{text:"[Ver Islas Conocidas]\\n\\n",bold:true,color:"dark_aqua",click_event:{action:"run_command",command:"/trigger sb_menu set 2"}},'
        '{text:"Donde caen petalos en silencio sobre el vacio, aguarda un legado oculto...",italic:true,color:"dark_purple"}'
        ']'
        ']}] 1'
    )
    write_mcfunction("ui/give_guide_book", [
        book_snbt,
        'playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1 1',
    ])

    write_mcfunction("ui/menu_main", [
        'tellraw @s [{"text":"\\n--- ","color":"dark_gray"},{"text":"MENU PRINCIPAL · SKYBLOCK SERIE","color":"gold","bold":true},{"text":" ---\\n","color":"dark_gray"},'
        '{"text":"[Tienda] ","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_shop"},"hover_event":{"action":"show_text","value":{"text":"Abrir tienda compra/venta","color":"green"}}},'
        '{"text":"[Misiones] ","color":"aqua","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest"},"hover_event":{"action":"show_text","value":{"text":"Ver 12 misiones y reto diario","color":"aqua"}}},'
        '{"text":"[Panel Serie] ","color":"light_purple","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event"},"hover_event":{"action":"show_text","value":{"text":"Eventos y acciones audiencia","color":"light_purple"}}},'
        '{"text":"[Islas] ","color":"yellow","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_menu set 2"},"hover_event":{"action":"show_text","value":{"text":"Guia de islas conocidas","color":"yellow"}}},'
        '{"text":"[Home] ","color":"gold","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_home"},"hover_event":{"action":"show_text","value":{"text":"Volver a tu isla (cooldown 30s)","color":"gold"}}},'
        '{"text":"[HUD]","color":"gray","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_hud"},"hover_event":{"action":"show_text","value":{"text":"Mostrar/ocultar sidebar","color":"white"}}}]',
    ])

    write_mcfunction("ui/menu_islands", [
        'tellraw @s [{"text":"\\n--- ","color":"dark_gray"},{"text":"ISLAS CONOCIDAS","color":"aqua","bold":true},{"text":" ---\\n","color":"dark_gray"},'
        '{"text":"Overworld:\\n","color":"green","bold":true},'
        '{"text":"• Desierto: ","color":"yellow"},{"text":"X=60 Y=64 Z=0\\n","color":"white"},'
        '{"text":"• Jungla: ","color":"green"},{"text":"X=-60 Y=68 Z=25\\n","color":"white"},'
        '{"text":"• Taiga Nevada: ","color":"aqua"},{"text":"X=0 Y=72 Z=-65\\n","color":"white"},'
        '{"text":"• Pantano: ","color":"dark_green"},{"text":"X=-55 Y=62 Z=-55\\n","color":"white"},'
        '{"text":"• Setas/Mineria: ","color":"red"},{"text":"X=55 Y=60 Z=55\\n","color":"white"},'
        '{"text":"• Santuario del End: ","color":"dark_purple"},{"text":"X=0 Y=76 Z=105\\n","color":"white"},'
        '{"text":"Nether (cruza tu portal):\\n","color":"gold","bold":true},'
        '{"text":"• Hub Central, Bosques Carmesi/Distorsionado, Fortaleza (Blazes) y Bastion\\n","color":"gray"},'
        '{"text":"???: ","color":"light_purple","bold":true},{"text":"Dicen que hay algo mas alla de las nubes...","color":"dark_purple","italic":true}]',
    ])

    write_mcfunction("ui/sidebar_update", [
        # Ceiling minutes remaining: (#timer + 1199) / 1200 (0 when timer <= 0)
        "scoreboard players set #mins_left sb_tmp 0",
        "execute if score #timer sb_event_timer matches 1.. run scoreboard players operation #mins_left sb_tmp = #timer sb_event_timer",
        "execute if score #timer sb_event_timer matches 1.. run scoreboard players add #mins_left sb_tmp 1199",
        "scoreboard players set #div1200 sb_tmp2 1200",
        "execute if score #timer sb_event_timer matches 1.. run scoreboard players operation #mins_left sb_tmp /= #div1200 sb_tmp2",
        # Update scores without resetting holders so display names persist cleanly
        "scoreboard players operation Dia sb_sidebar = #day sb_day",
        "scoreboard players operation SkyCoins sb_sidebar = @p sb_coins",
        "scoreboard players operation Nivel_Isla sb_sidebar = @p sb_level",
        "scoreboard players operation Misiones sb_sidebar = @p sb_quests_done",
        "scoreboard players operation Muertes sb_sidebar = @p sb_deaths",
        "scoreboard players operation Evento_min sb_sidebar = #mins_left sb_tmp",
        # Dynamic label when auto-events are paused vs active
        'execute if score #paused sb_event_paused matches 1 run scoreboard players display name Evento_min sb_sidebar {"text":"Evento (Pausa)","color":"gray"}',
        'execute unless score #paused sb_event_paused matches 1 run scoreboard players display name Evento_min sb_sidebar {"text":"Prox. Evento (min)","color":"light_purple"}',
        "execute if entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar",
        "execute unless entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar sb_sidebar",
    ])

    write_mcfunction("ui/trigger_router", [
        # Enable all triggers for all players every tick
        "execute as @a run scoreboard players enable @s sb_menu",
        "execute as @a run scoreboard players enable @s sb_shop",
        "execute as @a run scoreboard players enable @s sb_quest",
        "execute as @a run scoreboard players enable @s sb_event",
        "execute as @a run scoreboard players enable @s sb_home",
        "execute as @a run scoreboard players enable @s sb_hud",
        "execute as @a run scoreboard players enable @s sb_book",
        # Dispatch sb_menu
        "execute as @a[scores={sb_menu=1}] run function skyblock:ui/menu_main",
        "execute as @a[scores={sb_menu=2}] run function skyblock:ui/menu_islands",
        "execute as @a[scores={sb_menu=1..}] run scoreboard players set @s sb_menu 0",
        # Dispatch sb_book
        "execute as @a[scores={sb_book=1..}] run function skyblock:ui/give_guide_book",
        "execute as @a[scores={sb_book=1..}] run scoreboard players set @s sb_book 0",
        # Dispatch sb_hud toggle
        "execute as @a[scores={sb_hud=1..}] run function skyblock:ui/toggle_hud",
        "execute as @a[scores={sb_hud=1..}] run scoreboard players set @s sb_hud 0",
        # Dispatch sb_home safely
        "execute as @a[scores={sb_home=1..}] at @s run function skyblock:ui/cmd_home",
        "execute as @a[scores={sb_home=1..}] run scoreboard players set @s sb_home 0",
        # Dispatch sb_shop
        "execute as @a[scores={sb_shop=1..}] run function skyblock:economy/router",
        # Dispatch sb_quest
        "execute as @a[scores={sb_quest=1..}] run function skyblock:quests/router",
        # Dispatch sb_event (series panel & manual events)
        "execute as @a[scores={sb_event=1..}] at @s run function skyblock:series/router",
    ])

    write_mcfunction("ui/toggle_hud", [
        "execute if score @s sb_hud_off matches 1 run scoreboard players set @s sb_tmp 0",
        "execute unless score @s sb_hud_off matches 1 run scoreboard players set @s sb_tmp 1",
        "scoreboard players operation @s sb_hud_off = @s sb_tmp",
        'execute if score @s sb_hud_off matches 1 run tellraw @s {"text":"[HUD] Panel lateral ocultado.","color":"gray"}',
        'execute if score @s sb_hud_off matches 0 run tellraw @s {"text":"[HUD] Panel lateral activado.","color":"green"}',
        "function skyblock:ui/sidebar_update",
    ])

    write_mcfunction("ui/cmd_home", [
        'execute if score @s sb_home_cd matches 1.. run tellraw @s {"text":"[Home] Espera a que termine el cooldown de 30s.","color":"red"}',
        "execute if score @s sb_home_cd matches 1.. run return 0",
        # Prevent void-fall rescue cheat: must be at Y >= 0 and standing on a solid block (not air)
        'execute if entity @s[y=-64,dy=63] run tellraw @s {"text":"[Home] No puedes usar /home cayendo al vacio!","color":"red"}',
        "execute if entity @s[y=-64,dy=63] run return 0",
        'execute if block ~ ~-1 ~ minecraft:air run tellraw @s {"text":"[Home] Debes estar sobre suelo firme para usar /home.","color":"red"}',
        "execute if block ~ ~-1 ~ minecraft:air run return 0",
        "execute in minecraft:overworld run teleport @s 0.5 65.5 0.5 0 0",
        "scoreboard players set @s sb_home_cd 600",
        'playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.8 1.2',
        'tellraw @s {"text":"[Home] Regresaste a tu isla inicial.","color":"green"}',
    ])


# ---------------------------------------------------------------------------
# 7. Economy & Shop (sb_shop triggers)
# ---------------------------------------------------------------------------
SELL_ITEMS = [
    (11, "minecraft:cobblestone", 64, 15, "64 Adoquines"),
    (12, "minecraft:oak_log", 16, 20, "16 Troncos de Roble"),
    (13, "minecraft:wheat", 32, 25, "32 Trigo"),
    (14, "minecraft:rotten_flesh", 16, 30, "16 Carne Podrida"),
    (15, "minecraft:iron_ingot", 8, 40, "8 Lingotes de Hierro"),
    (16, "minecraft:diamond", 1, 100, "1 Diamante"),
]

BUY_ITEMS = [
    # Basic (21..25)
    (21, "minecraft:lava_bucket", 1, 150, "Cubo de Lava", "basic"),
    (22, "minecraft:ice", 1, 80, "Bloque de Hielo", "basic"),
    (23, "minecraft:dirt", 16, 60, "16 Tierra", "basic"),
    (24, "minecraft:sand", 16, 60, "16 Arena", "basic"),
    (25, "minecraft:gravel", 16, 60, "16 Grava", "basic"),
    # Mobs & Farms (31..34)
    (31, "minecraft:chicken_spawn_egg", 1, 150, "Huevo de Gallina", "mobs"),
    (32, "minecraft:sheep_spawn_egg", 1, 200, "Huevo de Oveja", "mobs"),
    (33, "minecraft:cow_spawn_egg", 1, 250, "Huevo de Vaca", "mobs"),
    (34, "minecraft:villager_spawn_egg", 1, 500, "Huevo de Aldeano", "mobs"),
    # Special (41..44)
    (41, "minecraft:sponge", 1, 300, "Esponja", "special"),
    (42, "minecraft:wither_skeleton_skull", 1, 600, "Cabeza de Wither", "special"),
    (43, "minecraft:netherite_upgrade_smithing_template", 1, 800, "Plantilla Netherita", "special"),
    (44, "ROULETTE", 1, 200, "Ticket de Ruleta", "special"),
]


def build_economy() -> None:
    router = [
        "# Shop Trigger Router",
        "execute if score @s sb_shop matches 1 run function skyblock:economy/shop_menu",
        "execute if score @s sb_shop matches 2 run function skyblock:economy/shop_sell",
        "execute if score @s sb_shop matches 3 run function skyblock:economy/shop_basic",
        "execute if score @s sb_shop matches 4 run function skyblock:economy/shop_mobs",
        "execute if score @s sb_shop matches 5 run function skyblock:economy/shop_special",
    ]
    for code, *_ in SELL_ITEMS:
        router.append(f"execute if score @s sb_shop matches {code} run function skyblock:economy/sell_{code}")
    for code, *_ in BUY_ITEMS:
        router.append(f"execute if score @s sb_shop matches {code} run function skyblock:economy/buy_{code}")
    router.append("scoreboard players set @s sb_shop 0")
    write_mcfunction("economy/router", router)

    # Category menu (default when bare /trigger sb_shop -> 1)
    write_mcfunction("economy/shop_menu", [
        'tellraw @s [{"text":"\\n--- ","color":"dark_gray"},{"text":"TIENDA SKYBLOCK SERIE","color":"green","bold":true},{"text":" ---\\n","color":"dark_gray"},'
        '{"text":"[1. Vender Recursos] ","color":"gold","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_shop set 2"}},'
        '{"text":"[2. Basicos] ","color":"aqua","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_shop set 3"}},'
        '{"text":"[3. Mobs] ","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_shop set 4"}},'
        '{"text":"[4. Especiales]","color":"light_purple","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_shop set 5"}}]',
    ])

    sell_menu_parts = ['{"text":"\\n--- VENDER RECURSOS ---\\n","color":"gold","bold":true}']
    for code, item_id, qty, price, label in SELL_ITEMS:
        sell_menu_parts.append(
            f'{{"text":"[{label} -> +{price}]\\n","color":"yellow","click_event":{{"action":"run_command","command":"/trigger sb_shop set {code}"}}}}'
        )
        bonus = int(price * 1.5)
        write_mcfunction(f"economy/sell_{code}", [
            f"execute store result score @s sb_tmp run clear @s {item_id} 0",
            f'execute if score @s sb_tmp matches ..{qty - 1} run tellraw @s {{"text":"[Tienda] Necesitas {label} para vender.","color":"red"}}',
            f"execute if score @s sb_tmp matches ..{qty - 1} run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1",
            f"execute if score @s sb_tmp matches ..{qty - 1} run return 0",
            f"clear @s {item_id} {qty}",
            f"execute unless score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins {price}",
            f"execute if score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins {bonus}",
            f'execute unless score #gold sb_gold_rush matches 1.. run tellraw @s {{"text":"[Tienda] Vendiste {label} por +{price} SkyCoins.","color":"green"}}',
            f'execute if score #gold sb_gold_rush matches 1.. run tellraw @s {{"text":"[Fiebre de Oro] Vendiste {label} por +{bonus} SkyCoins (+50%)!","color":"gold"}}',
            "execute if score #daily sb_daily_id matches 4 run scoreboard players add @s sb_daily_prog 1",
            "playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.9 1.2",
        ])
    write_mcfunction("economy/shop_sell", [f"tellraw @s [{','.join(sell_menu_parts)}]"])

    for cat, title, color in [("basic", "COMPRAR BASICOS", "aqua"), ("mobs", "MOBS Y GRANJAS", "green"), ("special", "ITEMS ESPECIALES", "light_purple")]:
        parts = [f'{{"text":"\\n--- {title} ---\\n","color":"{color}","bold":true}}']
        for code, item_id, qty, price, label, item_cat in BUY_ITEMS:
            if item_cat != cat:
                continue
            parts.append(
                f'{{"text":"[{label} ({price} SkyCoins)]\\n","color":"white","click_event":{{"action":"run_command","command":"/trigger sb_shop set {code}"}}}}'
            )
            if item_id == "ROULETTE":
                write_mcfunction(f"economy/buy_{code}", [
                    f'execute if score @s sb_coins matches ..{price - 1} run tellraw @s {{"text":"[Tienda] Necesitas {price} SkyCoins.","color":"red"}}',
                    f"execute if score @s sb_coins matches ..{price - 1} run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1",
                    f"execute if score @s sb_coins matches ..{price - 1} run return 0",
                    f"scoreboard players remove @s sb_coins {price}",
                    "function skyblock:events/start_roulette",
                ])
            else:
                write_mcfunction(f"economy/buy_{code}", [
                    f'execute if score @s sb_coins matches ..{price - 1} run tellraw @s {{"text":"[Tienda] Necesitas {price} SkyCoins.","color":"red"}}',
                    f"execute if score @s sb_coins matches ..{price - 1} run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1",
                    f"execute if score @s sb_coins matches ..{price - 1} run return 0",
                    f"scoreboard players remove @s sb_coins {price}",
                    f"give @s {item_id} {qty}",
                    f'tellraw @s {{"text":"[Tienda] Compraste {label} por {price} SkyCoins.","color":"green"}}',
                    "playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1",
                ])
        write_mcfunction(f"economy/shop_{cat}", [f"tellraw @s [{','.join(parts)}]"])


# ---------------------------------------------------------------------------
# 8. Quests, Daily Quest, Advancements & Ranks
# ---------------------------------------------------------------------------
QUESTS = [
    (1, "Picapedrero", "Mina 64 adoquines", 80, "minecraft:cobblestone"),
    (2, "Lenador", "Tala 16 troncos de roble", 80, "minecraft:oak_log"),
    (3, "Primera Fortuna", "Reune 200 SkyCoins", 100, "minecraft:gold_ingot"),
    (4, "Explorador del Desierto", "Visita la Isla del Desierto", 150, "minecraft:cactus"),
    (5, "Explorador de la Jungla", "Visita la Isla de la Jungla", 150, "minecraft:bamboo"),
    (6, "Minero de Setas", "Visita la Isla de Setas", 200, "minecraft:red_mushroom"),
    (7, "Viajero del Nether", "Entra al Nether Skyblock", 250, "minecraft:obsidian"),
    (8, "Cazador de Blazes", "Derrota 3 Blazes", 300, "minecraft:blaze_rod"),
    (9, "Alquimista Infernal", "Consigue verruga del Nether", 200, "minecraft:nether_wart"),
    (10, "Santuario del End", "Visita el Santuario del Portal del End", 300, "minecraft:end_portal_frame"),
    (11, "Mata Dragones", "Derrota al Ender Dragon", 1000, "minecraft:dragon_head"),
    (12, "Magnate del Cielo", "Reune 2000 SkyCoins", 500, "minecraft:diamond"),
]


def build_quests_and_advancements() -> None:
    router = [
        "# Quest Trigger Router",
        "execute if score @s sb_quest matches 1 run function skyblock:quests/menu",
        "execute if score @s sb_quest matches 11..22 run function skyblock:quests/claim_dispatch",
        "execute if score @s sb_quest matches 30 run function skyblock:quests/daily_claim",
        "execute if score @s sb_quest matches 2..10 run function skyblock:quests/menu",
        "execute if score @s sb_quest matches 23..29 run function skyblock:quests/menu",
        "execute if score @s sb_quest matches 31.. run function skyblock:quests/menu",
        "scoreboard players set @s sb_quest 0",
    ]
    write_mcfunction("quests/router", router)

    claim_dispatch = []
    for qid, title, desc, reward, _ in QUESTS:
        claim_dispatch.append(f"execute if score @s sb_quest matches {10 + qid} run function skyblock:quests/claim_{qid}")
        write_mcfunction(f"quests/claim_{qid}", [
            f'execute if score @s sb_q{qid} matches 2 run tellraw @s {{"text":"[Misiones] Ya reclamaste: {title}.","color":"gray"}}',
            f"execute if score @s sb_q{qid} matches 2 run return 0",
            f'execute unless score @s sb_q{qid} matches 1 run tellraw @s {{"text":"[Misiones] Aun no completas: {title} ({desc}).","color":"red"}}',
            f"execute unless score @s sb_q{qid} matches 1 run return 0",
            f"scoreboard players set @s sb_q{qid} 2",
            f"scoreboard players add @s sb_coins {reward}",
            "scoreboard players add @s sb_quests_done 1",
            "scoreboard players add @s sb_level 1",
            f'tellraw @s {{"text":"[MISION COMPLETADA] {title}! +{reward} SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}}',
            "playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1",
            "function skyblock:quests/rank_update",
        ])
    write_mcfunction("quests/claim_dispatch", claim_dispatch)

    menu_lines = ['tellraw @s [{"text":"\\n--- ","color":"dark_gray"},{"text":"MISIONES SKYBLOCK SERIE","color":"aqua","bold":true},{"text":" ---","color":"dark_gray"}]']
    for qid, title, desc, reward, _ in QUESTS:
        menu_lines.append(
            f'execute if score @s sb_q{qid} matches 2 run tellraw @s {{"text":"[✓] {qid}. {title} (Completada)","color":"gray"}}'
        )
        menu_lines.append(
            f'execute if score @s sb_q{qid} matches 1 run tellraw @s {{"text":"[★ RECLAMAR] {qid}. {title} (+{reward})","color":"green","bold":true,"click_event":{{"action":"run_command","command":"/trigger sb_quest set {10 + qid}"}}}}'
        )
        menu_lines.append(
            f'execute unless score @s sb_q{qid} matches 1..2 run tellraw @s {{"text":"[ ] {qid}. {title} - {desc} (+{reward})","color":"yellow"}}'
        )
    menu_lines.append(
        'tellraw @s [{"text":"\\n[Reto Diario - Reclamar]","color":"gold","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 30"},"hover_event":{"action":"show_text","value":{"text":"Recompensa: +120 SkyCoins","color":"yellow"}}}]'
    )
    write_mcfunction("quests/menu", menu_lines)

    check_lines = [
        "# Automatic quest condition checks (every 20 ticks)",
        "execute unless score @s sb_q1 matches 1..2 if score @s sb_cobble matches 64.. run function skyblock:quests/ready_1",
        "execute unless score @s sb_q2 matches 1..2 if score @s sb_logs matches 16.. run function skyblock:quests/ready_2",
        "execute unless score @s sb_q3 matches 1..2 if score @s sb_coins matches 200.. run function skyblock:quests/ready_3",
        "execute unless score @s sb_q4 matches 1..2 if entity @s[x=60,y=64,z=0,distance=..14] run function skyblock:quests/ready_4",
        "execute unless score @s sb_q5 matches 1..2 if entity @s[x=-60,y=68,z=25,distance=..14] run function skyblock:quests/ready_5",
        "execute unless score @s sb_q6 matches 1..2 if entity @s[x=55,y=60,z=55,distance=..14] run function skyblock:quests/ready_6",
        'execute unless score @s sb_q7 matches 1..2 if entity @s[nbt={Dimension:"minecraft:the_nether"}] run function skyblock:quests/ready_7',
        "execute unless score @s sb_q8 matches 1..2 if score @s sb_blaze_k matches 3.. run function skyblock:quests/ready_8",
        "execute store result score @s sb_tmp run clear @s minecraft:nether_wart 0",
        "execute unless score @s sb_q9 matches 1..2 if score @s sb_tmp matches 1.. run function skyblock:quests/ready_9",
        "execute unless score @s sb_q10 matches 1..2 if entity @s[x=0,y=76,z=105,distance=..14] run function skyblock:quests/ready_10",
        "execute unless score @s sb_q11 matches 1..2 if score @s sb_dragon_k matches 1.. run function skyblock:quests/ready_11",
        "execute unless score @s sb_q12 matches 1..2 if score @s sb_coins matches 2000.. run function skyblock:quests/ready_12",
        # Daily quest delta tracking (current value minus day baseline)
        "execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_prog = @s sb_cobble",
        "execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base",
        "execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_prog = @s sb_kills",
        "execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base",
        "execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_prog = @s sb_logs",
        "execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base",
    ]
    write_mcfunction("quests/check_progress", check_lines)

    write_mcfunction("quests/daily_snapshot", [
        "# Snapshot current stats as baseline for today's daily quest",
        "execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_base = @s sb_cobble",
        "execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_base = @s sb_kills",
        "execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_base = @s sb_logs",
        "execute if score #daily sb_daily_id matches 4 run scoreboard players set @s sb_daily_base 0",
        "scoreboard players set @s sb_daily_prog 0",
        "scoreboard players set @s sb_daily_done 0",
    ])

    for qid, title, _, _, _ in QUESTS:
        write_mcfunction(f"quests/ready_{qid}", [
            f"scoreboard players set @s sb_q{qid} 1",
            f"advancement grant @s only skyblock:q{qid}",
            f'tellraw @s [{{"text":"[Mision Lista] ","color":"aqua","bold":true}},{{"text":"{title} ","color":"yellow"}},{{"text":"[Reclamar]","color":"green","bold":true,"click_event":{{"action":"run_command","command":"/trigger sb_quest set {10 + qid}"}}}}]',
            "playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4",
        ])

    write_mcfunction("quests/daily_rotate", [
        "scoreboard players operation #last_day sb_last_day = #day sb_day",
        "scoreboard players add #daily sb_daily_id 1",
        "execute if score #daily sb_daily_id matches 5.. run scoreboard players set #daily sb_daily_id 1",
        "execute as @a run function skyblock:quests/daily_snapshot",
        'execute if score #daily sb_daily_id matches 1 run tellraw @a {"text":"[Reto Diario] Hoy: Mina 16 adoquines y reclama +120 SkyCoins!","color":"gold"}',
        'execute if score #daily sb_daily_id matches 2 run tellraw @a {"text":"[Reto Diario] Hoy: Derrota 3 mobs y reclama +120 SkyCoins!","color":"gold"}',
        'execute if score #daily sb_daily_id matches 3 run tellraw @a {"text":"[Reto Diario] Hoy: Tala 8 troncos de roble y reclama +120 SkyCoins!","color":"gold"}',
        'execute if score #daily sb_daily_id matches 4 run tellraw @a {"text":"[Reto Diario] Hoy: Haz 1 venta en la tienda y reclama +120 SkyCoins!","color":"gold"}',
    ])

    write_mcfunction("quests/daily_claim", [
        'execute if score @s sb_daily_done matches 1 run tellraw @s {"text":"[Reto Diario] Ya reclamaste el reto de hoy.","color":"gray"}',
        "execute if score @s sb_daily_done matches 1 run return 0",
        'execute if score #daily sb_daily_id matches 1 if score @s sb_daily_prog matches ..15 run tellraw @s {"text":"[Reto Diario] Mina 16 adoquines hoy para reclamar.","color":"red"}',
        "execute if score #daily sb_daily_id matches 1 if score @s sb_daily_prog matches ..15 run return 0",
        'execute if score #daily sb_daily_id matches 2 if score @s sb_daily_prog matches ..2 run tellraw @s {"text":"[Reto Diario] Derrota 3 mobs hoy para reclamar.","color":"red"}',
        "execute if score #daily sb_daily_id matches 2 if score @s sb_daily_prog matches ..2 run return 0",
        'execute if score #daily sb_daily_id matches 3 if score @s sb_daily_prog matches ..7 run tellraw @s {"text":"[Reto Diario] Tala 8 troncos de roble hoy para reclamar.","color":"red"}',
        "execute if score #daily sb_daily_id matches 3 if score @s sb_daily_prog matches ..7 run return 0",
        'execute if score #daily sb_daily_id matches 4 if score @s sb_daily_prog matches ..0 run tellraw @s {"text":"[Reto Diario] Haz al menos 1 venta en la tienda hoy para reclamar.","color":"red"}',
        "execute if score #daily sb_daily_id matches 4 if score @s sb_daily_prog matches ..0 run return 0",
        "scoreboard players set @s sb_daily_done 1",
        "scoreboard players add @s sb_coins 120",
        'tellraw @s {"text":"[Reto Diario] Recompensa reclamada: +120 SkyCoins!","color":"green","bold":true}',
        "playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 1 1.3",
    ])

    write_mcfunction("quests/rank_update", [
        "execute if score @s sb_quests_done matches 3..5 if score @s sb_rank matches ..0 run function skyblock:quests/set_rank_1",
        "execute if score @s sb_quests_done matches 6..8 if score @s sb_rank matches ..1 run function skyblock:quests/set_rank_2",
        "execute if score @s sb_quests_done matches 9..11 if score @s sb_rank matches ..2 run function skyblock:quests/set_rank_3",
        "execute if score @s sb_quests_done matches 12.. if score @s sb_rank matches ..3 run function skyblock:quests/set_rank_4",
    ])
    for rid, label, color in [(1, "Colono", "green"), (2, "Arquitecto", "aqua"), (3, "Conquistador", "light_purple"), (4, "Leyenda", "gold")]:
        write_mcfunction(f"quests/set_rank_{rid}", [
            f"scoreboard players set @s sb_rank {rid}",
            f"team join sb_r{rid} @s",
            f'title @s title {{"text":"RANGO ASCENDIDO","color":"{color}","bold":true}}',
            f'title @s subtitle {{"text":"[{label}]","color":"white"}}',
            f'tellraw @a [{{"text":"[Rango] ","color":"gold","bold":true}},{{"selector":"@s"}},{{"text":" ahora es ","color":"white"}},{{"text":"[{label}]","color":"{color}","bold":true}}]',
            "playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.1",
        ])

    # Advancements (singular advancement/ folder, icon.id for 26.4.1)
    write_json(SB_ADV / "root.json", {
        "display": {
            "icon": {"id": "minecraft:grass_block"},
            "title": {"text": "Skyblock Serie", "color": "gold", "bold": True},
            "description": {"text": "Progresion especial de giutaca123"},
            "background": "minecraft:textures/block/light_blue_concrete.png",
            "show_toast": False,
            "announce_to_chat": False,
            "hidden": False,
        },
        "criteria": {"start": {"trigger": "minecraft:tick"}},
    })
    for qid, title, desc, _, icon_id in QUESTS:
        parent = "skyblock:root" if qid <= 3 else f"skyblock:q{qid - 3}"
        write_json(SB_ADV / f"q{qid}.json", {
            "parent": parent,
            "display": {
                "icon": {"id": icon_id},
                "title": {"text": title},
                "description": {"text": desc},
                "frame": "challenge" if qid in (8, 11, 12) else "task",
                "show_toast": True,
                "announce_to_chat": True,
                "hidden": False,
            },
            "criteria": {"done": {"trigger": "minecraft:impossible"}},
        })
    # Hidden advancement for the Secret Island
    write_json(SB_ADV / "secret_island.json", {
        "parent": "skyblock:root",
        "display": {
            "icon": {"id": "minecraft:amethyst_cluster"},
            "title": {"text": "Mas Alla del Horizonte", "color": "light_purple"},
            "description": {"text": "???"},
            "frame": "challenge",
            "show_toast": True,
            "announce_to_chat": True,
            "hidden": True,
        },
        "criteria": {"found": {"trigger": "minecraft:impossible"}},
    })


# ---------------------------------------------------------------------------
# 9. Dynamic Events (15-20 min) & Creator / Audience Series Panel
# ---------------------------------------------------------------------------
def build_events_and_series() -> None:
    write_mcfunction("events/scheduler", [
        "execute if score #paused sb_event_paused matches 1 run return 0",
        "scoreboard players remove #timer sb_event_timer 1",
        "execute if score #timer sb_event_timer matches ..0 run function skyblock:events/trigger_random",
    ])

    write_mcfunction("events/trigger_random", [
        # Reset timer randomly to 18000..24000 ticks (15..20 min)
        "function skyblock:util/next_rng",
        "scoreboard players set #span sb_rng 6001",
        "scoreboard players operation #out sb_rng %= #span sb_rng",
        "scoreboard players set #timer sb_event_timer 18000",
        "scoreboard players operation #timer sb_event_timer += #out sb_rng",
        # Choose event 1..5
        "function skyblock:util/next_rng",
        "scoreboard players set #five sb_rng 5",
        "scoreboard players operation #out sb_rng %= #five sb_rng",
        "scoreboard players add #out sb_rng 1",
        "execute as @p at @s if score #out sb_rng matches 1 run function skyblock:events/start_supply_drop",
        "execute as @p at @s if score #out sb_rng matches 2 run function skyblock:events/start_epic_trader",
        "execute as @p at @s if score #out sb_rng matches 3 run function skyblock:events/start_mini_raid",
        "execute as @p at @s if score #out sb_rng matches 4 run function skyblock:events/start_gold_rush",
        "execute as @p at @s if score #out sb_rng matches 5 run function skyblock:events/start_roulette",
    ])

    write_mcfunction("events/start_supply_drop", [
        "# Safe Supply Drop near player, fallback to starter island (3, 65, 0)",
        'execute unless block ~2 ~-1 ~ minecraft:air run setblock ~2 ~ ~ minecraft:chest{LootTable:"skyblock:chests/supply_drop"}',
        'execute if block ~2 ~-1 ~ minecraft:air in minecraft:overworld run setblock 3 65 0 minecraft:chest{LootTable:"skyblock:chests/supply_drop"}',
        "particle minecraft:totem_of_undying ~2 ~1 ~ 0.6 0.8 0.6 0.1 40",
        "playsound minecraft:entity.firework_rocket.launch master @a ~ ~ ~ 1 1",
        'title @a title {"text":"SUPPLY DROP","color":"gold","bold":true}',
        'title @a subtitle {"text":"Cofre de suministros recibido","color":"yellow"}',
        'tellraw @a {"text":"[EVENTO] Cayo un Supply Drop! Revisa tu isla (o X=3 Y=65 Z=0).","color":"gold","bold":true}',
    ])

    write_mcfunction("events/start_epic_trader", [
        "kill @e[tag=sb_epic_trader]",
        "scoreboard players set #trader sb_trader_timer 6000",
        'summon minecraft:wandering_trader ~1 ~ ~ {Tags:["sb_epic_trader"],Invulnerable:1b,PersistenceRequired:1b,CustomName:{text:"Mercader Epico",color:"aqua",bold:true},CustomNameVisible:1b,Offers:{Recipes:['
        '{buy:{id:"minecraft:emerald",count:4},sell:{id:"minecraft:diamond",count:2},maxUses:8},'
        '{buy:{id:"minecraft:cobblestone",count:64},sell:{id:"minecraft:emerald",count:3},maxUses:12},'
        '{buy:{id:"minecraft:emerald",count:6},sell:{id:"minecraft:ender_pearl",count:4},maxUses:6},'
        '{buy:{id:"minecraft:emerald",count:10},sell:{id:"minecraft:golden_apple",count:2},maxUses:4},'
        '{buy:{id:"minecraft:emerald",count:8},sell:{id:"minecraft:blaze_rod",count:2},maxUses:6},'
        '{buy:{id:"minecraft:emerald",count:16},sell:{id:"minecraft:netherite_upgrade_smithing_template",count:1},maxUses:2}'
        ']}}',
        'bossbar set skyblock:event_bar name {"text":"Mercader Epico activo","color":"aqua"}',
        "bossbar set skyblock:event_bar color blue",
        "bossbar set skyblock:event_bar max 6000",
        "bossbar set skyblock:event_bar value 6000",
        "bossbar set skyblock:event_bar visible true",
        'tellraw @a {"text":"[EVENTO] El Mercader Epico estara 5 minutos cerca de ti!","color":"aqua","bold":true}',
        "playsound minecraft:entity.wandering_trader.yes master @a ~ ~ ~ 1 1",
    ])

    write_mcfunction("events/trader_tick", [
        "scoreboard players remove #trader sb_trader_timer 1",
        "execute store result bossbar skyblock:event_bar value run scoreboard players get #trader sb_trader_timer",
        "execute if score #trader sb_trader_timer matches ..0 run kill @e[tag=sb_epic_trader]",
        "execute if score #trader sb_trader_timer matches ..0 run bossbar set skyblock:event_bar visible false",
        'execute if score #trader sb_trader_timer matches ..0 run tellraw @a {"text":"[EVENTO] El Mercader Epico se ha marchado.","color":"gray"}',
    ])

    write_mcfunction("events/start_mini_raid", [
        'title @a title {"text":"MINI-INVASION","color":"red","bold":true}',
        'title @a subtitle {"text":"Derrota al Capitan (+250 SkyCoins)","color":"yellow"}',
        'tellraw @a {"text":"[EVENTO] Una mini-invasion se acerca! Derrota al Capitan para ganar +250 SkyCoins.","color":"red","bold":true}',
        "playsound minecraft:event.raid.horn master @a ~ ~ ~ 0.9 1",
        'summon minecraft:zombie ~4 ~1 ~ {Tags:["sb_raid_mob"]}',
        'summon minecraft:skeleton ~-4 ~1 ~ {Tags:["sb_raid_mob"]}',
        'summon minecraft:zombie ~ ~1 ~4 {Tags:["sb_raid_boss","sb_raid_mob"],CustomName:{text:"Capitan de Invasion",color:"red",bold:true},CustomNameVisible:1b,Health:40.0f,attributes:[{id:"minecraft:max_health",base:40.0d}]}',
        "scoreboard players set #raid_alive sb_state 1",
    ])

    write_mcfunction("events/raid_tick", [
        "execute if score #raid_alive sb_state matches 1 unless entity @e[tag=sb_raid_boss] run function skyblock:events/raid_victory",
    ])

    write_mcfunction("events/raid_victory", [
        "scoreboard players set #raid_alive sb_state 0",
        "scoreboard players add @a sb_coins 250",
        'tellraw @a {"text":"[EVENTO] Victoria contra el Capitan! +250 SkyCoins.","color":"green","bold":true}',
        "playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 0.9 1.2",
    ])

    write_mcfunction("events/start_gold_rush", [
        "scoreboard players set #gold sb_gold_rush 6000",
        'bossbar set skyblock:event_bar name {"text":"Fiebre de Oro (+50% ventas)","color":"gold"}',
        "bossbar set skyblock:event_bar color yellow",
        "bossbar set skyblock:event_bar max 6000",
        "bossbar set skyblock:event_bar value 6000",
        "bossbar set skyblock:event_bar visible true",
        'title @a title {"text":"FIEBRE DE ORO","color":"gold","bold":true}',
        'title @a subtitle {"text":"+50% SkyCoins en tienda (5 min)","color":"yellow"}',
        'tellraw @a {"text":"[EVENTO] Fiebre de Oro activa por 5 minutos! Vende tus recursos con +50% extra.","color":"gold","bold":true}',
        "playsound minecraft:block.bell.use master @a ~ ~ ~ 1 1",
    ])

    write_mcfunction("events/gold_rush_tick", [
        "scoreboard players remove #gold sb_gold_rush 1",
        "execute store result bossbar skyblock:event_bar value run scoreboard players get #gold sb_gold_rush",
        "execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.5 0.8 0.05 1",
        "execute if score #gold sb_gold_rush matches ..0 run bossbar set skyblock:event_bar visible false",
        'execute if score #gold sb_gold_rush matches ..0 run tellraw @a {"text":"[EVENTO] La Fiebre de Oro ha terminado.","color":"gray"}',
    ])

    write_mcfunction("events/start_roulette", [
        "function skyblock:util/next_rng",
        "scoreboard players set #six sb_rng 6",
        "scoreboard players operation #out sb_rng %= #six sb_rng",
        "execute if score #out sb_rng matches 0 run function skyblock:events/roulette_0",
        "execute if score #out sb_rng matches 1 run function skyblock:events/roulette_1",
        "execute if score #out sb_rng matches 2 run function skyblock:events/roulette_2",
        "execute if score #out sb_rng matches 3 run function skyblock:events/roulette_3",
        "execute if score #out sb_rng matches 4 run function skyblock:events/roulette_4",
        "execute if score #out sb_rng matches 5 run function skyblock:events/roulette_5",
    ])

    write_mcfunction("events/roulette_0", [
        "effect give @s minecraft:haste 180 1 true",
        "effect give @s minecraft:speed 180 0 true",
        'tellraw @s {"text":"[RULETA] Bendicion del Minero: Prisa II y Velocidad por 3 min!","color":"aqua","bold":true}',
        "playsound minecraft:entity.player.levelup master @s ~ ~ ~ 1 1.2",
    ])
    write_mcfunction("events/roulette_1", [
        "xp add @s 80 points",
        'tellraw @s {"text":"[RULETA] Lluvia de Experiencia (+80 XP)!","color":"green","bold":true}',
        "playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 1 1",
    ])
    write_mcfunction("events/roulette_2", [
        "scoreboard players add @s sb_coins 120",
        "particle minecraft:explosion ~ ~1 ~ 0.3 0.3 0.3 0.1 5",
        'tellraw @s {"text":"[RULETA] Cofre Bromista! Susto seguro +120 SkyCoins de consuelo.","color":"yellow","bold":true}',
        "playsound minecraft:entity.creeper.primed master @s ~ ~ ~ 0.8 1.2",
    ])
    write_mcfunction("events/roulette_3", [
        "summon minecraft:chicken ~1 ~1 ~",
        "summon minecraft:sheep ~-1 ~1 ~",
        'tellraw @s {"text":"[RULETA] Refuerzo de Granja: llegaron 2 animales amigos!","color":"green","bold":true}',
        "playsound minecraft:entity.chicken.egg master @s ~ ~ ~ 1 1",
    ])
    write_mcfunction("events/roulette_4", [
        "weather thunder 1200",
        "scoreboard players add @s sb_coins 100",
        'tellraw @s {"text":"[RULETA] Tormenta Dramatica +100 SkyCoins!","color":"dark_aqua","bold":true}',
        "playsound minecraft:entity.lightning_bolt.thunder master @s ~ ~ ~ 0.6 1",
    ])
    write_mcfunction("events/roulette_5", [
        "scoreboard players add @s sb_coins 300",
        'tellraw @s {"text":"[RULETA] JACKPOT!! Ganaste +300 SkyCoins!","color":"gold","bold":true}',
        "playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.2",
    ])

    # Series / Audience Control Panel
    write_mcfunction("series/router", [
        "execute if score @s sb_event matches 1 run function skyblock:series/panel_menu",
        "execute if score @s sb_event matches 11 run function skyblock:events/start_supply_drop",
        "execute if score @s sb_event matches 12 run function skyblock:events/start_epic_trader",
        "execute if score @s sb_event matches 13 run function skyblock:events/start_mini_raid",
        "execute if score @s sb_event matches 14 run function skyblock:events/start_gold_rush",
        "execute if score @s sb_event matches 15 run function skyblock:events/start_roulette",
        "execute if score @s sb_event matches 16 run function skyblock:series/sub_gift",
        "execute if score @s sb_event matches 17 run function skyblock:series/express_challenge",
        "execute if score @s sb_event matches 18 run function skyblock:series/safe_troll",
        "execute if score @s sb_event matches 19 run function skyblock:series/poll_start",
        "execute if score @s sb_event matches 20 run function skyblock:series/toggle_pause",
        "execute if score @s sb_event matches 21 run function skyblock:series/poll_vote_a",
        "execute if score @s sb_event matches 22 run function skyblock:series/poll_vote_b",
        "execute if score @s sb_event matches 2..10 run function skyblock:series/panel_menu",
        "execute if score @s sb_event matches 23.. run function skyblock:series/panel_menu",
        "scoreboard players set @s sb_event 0",
    ])

    write_mcfunction("series/panel_menu", [
        'tellraw @s [{"text":"\\n--- ","color":"dark_gray"},{"text":"PANEL DE SERIE / AUDIENCIA","color":"light_purple","bold":true},{"text":" ---\\n","color":"dark_gray"},'
        '{"text":"[Supply Drop] ","color":"gold","click_event":{"action":"run_command","command":"/trigger sb_event set 11"}},'
        '{"text":"[Mercader] ","color":"aqua","click_event":{"action":"run_command","command":"/trigger sb_event set 12"}},'
        '{"text":"[Mini-Invasion] ","color":"red","click_event":{"action":"run_command","command":"/trigger sb_event set 13"}},'
        '{"text":"[Fiebre Oro] ","color":"yellow","click_event":{"action":"run_command","command":"/trigger sb_event set 14"}},'
        '{"text":"[Ruleta]\\n","color":"blue","click_event":{"action":"run_command","command":"/trigger sb_event set 15"}},'
        '{"text":"[Regalo Suscriptor] ","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 16"}},'
        '{"text":"[Reto Express] ","color":"light_purple","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 17"}},'
        '{"text":"[Troll Seguro] ","color":"red","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 18"}},'
        '{"text":"[Encuesta A/B] ","color":"aqua","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 19"}},'
        '{"text":"[Pausar/Reanudar]","color":"gray","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 20"}}]',
    ])

    write_mcfunction("series/toggle_pause", [
        "execute if score #paused sb_event_paused matches 1 run scoreboard players set #next sb_tmp 0",
        "execute unless score #paused sb_event_paused matches 1 run scoreboard players set #next sb_tmp 1",
        "scoreboard players operation #paused sb_event_paused = #next sb_tmp",
        'execute if score #paused sb_event_paused matches 1 run tellraw @a {"text":"[Serie] Eventos automaticos PAUSADOS.","color":"yellow"}',
        'execute if score #paused sb_event_paused matches 0 run tellraw @a {"text":"[Serie] Eventos automaticos REANUDADOS.","color":"green"}',
    ])

    write_mcfunction("series/sub_gift", [
        'execute unless block ~2 ~-1 ~ minecraft:air run setblock ~2 ~ ~ minecraft:chest{LootTable:"skyblock:chests/subscriber_gift"}',
        'execute if block ~2 ~-1 ~ minecraft:air in minecraft:overworld run setblock 3 65 0 minecraft:chest{LootTable:"skyblock:chests/subscriber_gift"}',
        'title @a title {"text":"¡Regalo de la Comunidad!","color":"green","bold":true}',
        'title @a subtitle {"text":"Gracias por apoyar a giutaca123","color":"gold"}',
        'tellraw @a {"text":"[COMUNIDAD] Se entrego un Regalo de Suscriptor! Revisa tu isla (o X=3 Y=65 Z=0).","color":"green","bold":true}',
        "playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 0.9 1.3",
    ])

    write_mcfunction("series/express_challenge", [
        "scoreboard players set #cid sb_challenge_id 1",
        "scoreboard players set #ct sb_challenge_t 3600",
        "scoreboard players operation #base_dmg sb_challenge_p = @s sb_dmg",
        'bossbar set skyblock:event_bar name {"text":"Reto Express: 3 min sin dano!","color":"light_purple"}',
        "bossbar set skyblock:event_bar color purple",
        "bossbar set skyblock:event_bar max 3600",
        "bossbar set skyblock:event_bar value 3600",
        "bossbar set skyblock:event_bar visible true",
        'tellraw @a {"text":"[RETO EXPRESS] Sobrevive 3 minutos sin recibir dano para ganar +200 SkyCoins!","color":"light_purple","bold":true}',
    ])

    write_mcfunction("series/challenge_tick", [
        "scoreboard players remove #ct sb_challenge_t 1",
        "execute store result bossbar skyblock:event_bar value run scoreboard players get #ct sb_challenge_t",
        "execute if entity @p[scores={sb_dmg=1..}] if score @p sb_dmg > #base_dmg sb_challenge_p run function skyblock:series/challenge_fail",
        "execute if score #cid sb_challenge_id matches 1 if score #ct sb_challenge_t matches ..0 run function skyblock:series/challenge_win",
    ])

    write_mcfunction("series/challenge_fail", [
        "scoreboard players set #cid sb_challenge_id 0",
        "bossbar set skyblock:event_bar visible false",
        'tellraw @a {"text":"[RETO EXPRESS] Fallaste al recibir dano! Intentalo de nuevo luego.","color":"red"}',
        "playsound minecraft:entity.villager.no master @a ~ ~ ~ 0.9 0.9",
    ])

    write_mcfunction("series/challenge_win", [
        "scoreboard players set #cid sb_challenge_id 0",
        "bossbar set skyblock:event_bar visible false",
        "scoreboard players add @a sb_coins 200",
        'tellraw @a {"text":"[RETO EXPRESS] SUPERADO! +200 SkyCoins.","color":"green","bold":true}',
        "playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 1 1.2",
    ])

    write_mcfunction("series/safe_troll", [
        "function skyblock:util/next_rng",
        "scoreboard players set #three sb_rng 3",
        "scoreboard players operation #out sb_rng %= #three sb_rng",
        "execute if score #out sb_rng matches 0 run function skyblock:series/troll_chickens",
        "execute if score #out sb_rng matches 1 run function skyblock:series/troll_spook",
        "execute if score #out sb_rng matches 2 run function skyblock:series/troll_confetti",
    ])
    write_mcfunction("series/troll_chickens", [
        "summon minecraft:chicken ~ ~4 ~1",
        "summon minecraft:chicken ~1 ~4 ~",
        "summon minecraft:chicken ~-1 ~4 ~",
        "summon minecraft:chicken ~ ~4 ~-1",
        'tellraw @a {"text":"[TROLL] Lluvia de pollos de la audiencia!","color":"yellow","bold":true}',
        "playsound minecraft:entity.chicken.ambient master @a ~ ~ ~ 1 1.2",
    ])
    write_mcfunction("series/troll_spook", [
        "effect give @s minecraft:blindness 6 0 true",
        "playsound minecraft:entity.elder_guardian.curse master @s ~ ~ ~ 0.7 1",
        'tellraw @a {"text":"[TROLL] Susto cosmico de 6 segundos! (100% seguro)","color":"dark_purple","bold":true}',
    ])
    write_mcfunction("series/troll_confetti", [
        "playsound minecraft:entity.tnt.primed master @s ~ ~ ~ 1 1",
        "particle minecraft:heart ~ ~1.5 ~ 0.8 0.8 0.8 0.1 20",
        "particle minecraft:totem_of_undying ~ ~1.5 ~ 0.8 0.8 0.8 0.2 35",
        'tellraw @a {"text":"[TROLL] TNT falso con confeti! Tu isla esta a salvo.","color":"green","bold":true}',
    ])

    write_mcfunction("series/poll_start", [
        'tellraw @a [{"text":"\\n--- ","color":"dark_gray"},{"text":"ENCUESTA DE LA AUDIENCIA","color":"aqua","bold":true},{"text":" ---\\n","color":"dark_gray"},'
        '{"text":"[OPCION A: Riesgo / Recompensa (Mini-Invasion)]\\n","color":"red","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 21"}},'
        '{"text":"[OPCION B: Suministros Seguros (Supply Drop)]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_event set 22"}}]',
    ])
    write_mcfunction("series/poll_vote_a", [
        'tellraw @a {"text":"[ENCUESTA] Gano la Opcion A: Riesgo / Recompensa!","color":"red","bold":true}',
        "function skyblock:events/start_mini_raid",
    ])
    write_mcfunction("series/poll_vote_b", [
        'tellraw @a {"text":"[ENCUESTA] Gano la Opcion B: Suministros Seguros!","color":"green","bold":true}',
        "function skyblock:events/start_supply_drop",
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Skyblock Serie world and/or datapack for Minecraft 26.4.1 (Horizon).")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Target world directory (defaults to parent of tools/).",
    )
    parser.add_argument(
        "--datapack-only",
        action="store_true",
        help="Regenerate only datapacks/skyblock_serie without touching NBT/save files.",
    )
    args = parser.parse_args()
    configure_paths(args.output)

    mode = "datapack only" if args.datapack_only else "full world + datapack"
    print(f"Building '{WORLD_NAME}' ({mode}) in: {WORLD_DIR}")
    if not args.datapack_only:
        build_nbt_files()
    build_pack_meta()
    build_loot_tables()
    build_core()
    build_world_functions()
    build_ui()
    build_economy()
    build_quests_and_advancements()
    build_events_and_series()
    print("Build completed successfully.")


if __name__ == "__main__":
    main()
