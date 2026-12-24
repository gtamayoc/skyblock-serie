#!/usr/bin/env python3
"""Automated Quality Gate validator for the 'Skyblock Serie' Minecraft 26.4.1 map.

Checks:
1. Required NBT/datapack files exist.
2. level.dat, world_gen_settings.dat, game_rules.dat decompress and match 26.4.1 rules.
3. pack.mcmeta uses min_format=129 and max_format=129; no legacy plural folders.
4. All JSON files parse cleanly.
5. All .mcfunction files pass strict 26.4.1 static checks:
   - No leading '/' on commands.
   - No legacy syntax (clickEvent, hoverEvent, Count:, icon.item, camelCase gamerules).
   - Every `function skyblock:<path>` points to an existing .mcfunction file.
   - Every `skyblock:chests/<name>` points to an existing loot table .json file.
   - Balanced {}, [], and double quotes on SNBT/JSON commands.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import struct
import sys
from pathlib import Path
from typing import Any

WORLD_DIR = Path(__file__).resolve().parent.parent
DP_DIR = WORLD_DIR / "datapacks" / "skyblock_serie"
DATA_DIR = DP_DIR / "data"
SB_FN = DATA_DIR / "skyblock" / "function"
SB_LOOT = DATA_DIR / "skyblock" / "loot_table" / "chests"


def configure_paths(world_dir: Path) -> None:
    global WORLD_DIR, DP_DIR, DATA_DIR, SB_FN, SB_LOOT
    WORLD_DIR = world_dir.resolve()
    DP_DIR = WORLD_DIR / "datapacks" / "skyblock_serie"
    DATA_DIR = DP_DIR / "data"
    SB_FN = DATA_DIR / "skyblock" / "function"
    SB_LOOT = DATA_DIR / "skyblock" / "loot_table" / "chests"

EXPECTED_DATA_VERSION = 5141
EXPECTED_PACK_FORMAT = 129
EXPECTED_WORLD_NAME = "Skyblock Serie"


def read_nbt_gz(path: Path) -> Any:
    with gzip.open(path, "rb") as f:
        def r(fmt: str) -> Any:
            s = struct.calcsize(fmt)
            data = f.read(s)
            if len(data) != s:
                raise ValueError(f"Unexpected EOF reading {path}")
            return struct.unpack(fmt, data)[0]

        def rs() -> str:
            ln = r(">H")
            return f.read(ln).decode("utf-8", "replace")

        def rt(t: int) -> Any:
            if t == 1:
                return r(">b")
            if t == 2:
                return r(">h")
            if t == 3:
                return r(">i")
            if t == 4:
                return r(">q")
            if t == 5:
                return r(">f")
            if t == 6:
                return r(">d")
            if t == 7:
                ln = r(">i")
                return f.read(ln)
            if t == 8:
                return rs()
            if t == 9:
                et = r(">b")
                ln = r(">i")
                return [rt(et) for _ in range(ln)]
            if t == 10:
                d = {}
                while True:
                    nt = r(">b")
                    if nt == 0:
                        break
                    k = rs()
                    d[k] = rt(nt)
                return d
            if t == 11:
                ln = r(">i")
                return [r(">i") for _ in range(ln)]
            if t == 12:
                ln = r(">i")
                return [r(">q") for _ in range(ln)]
            raise ValueError(f"Unknown NBT tag {t} in {path}")

        root_type = r(">b")
        if root_type != 10:
            raise ValueError(f"Root tag must be compound (10), got {root_type}")
        _ = rs()
        return rt(root_type)


def check_balanced(line: str) -> str | None:
    stack: list[str] = []
    in_str: str | None = None
    escaped = False
    pairs = {"{": "}", "[": "]"}
    closing = {"}": "{", "]": "["}
    for ch in line:
        if escaped:
            escaped = False
            continue
        if in_str:
            if ch == "\\":
                escaped = True
            elif ch == in_str:
                in_str = None
            continue
        if ch in ('"', "'"):
            in_str = ch
        elif ch in pairs:
            stack.append(ch)
        elif ch in closing:
            if not stack or stack[-1] != closing[ch]:
                return f"Unmatched '{ch}'"
            stack.pop()
    if in_str:
        return f"Unclosed quote {in_str}"
    if stack:
        return f"Unclosed '{stack[-1]}'"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Skyblock Serie world and datapack.")
    parser.add_argument(
        "--world-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="World directory to validate (defaults to parent of tools/).",
    )
    args = parser.parse_args()
    configure_paths(args.world_dir)

    errors: list[str] = []
    checks = 0

    def require(cond: bool, msg: str) -> None:
        nonlocal checks
        checks += 1
        if not cond:
            errors.append(msg)

    # 1. Required files
    required_files = [
        WORLD_DIR / "level.dat",
        WORLD_DIR / "data" / "minecraft" / "world_gen_settings.dat",
        WORLD_DIR / "data" / "minecraft" / "game_rules.dat",
        DP_DIR / "pack.mcmeta",
        DATA_DIR / "minecraft" / "tags" / "function" / "load.json",
        DATA_DIR / "minecraft" / "tags" / "function" / "tick.json",
    ]
    for fp in required_files:
        require(fp.is_file(), f"Missing required file: {fp}")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    # 2. NBT validations
    level = read_nbt_gz(WORLD_DIR / "level.dat")["Data"]
    require(level.get("DataVersion") == EXPECTED_DATA_VERSION, f"level.dat DataVersion != {EXPECTED_DATA_VERSION}")
    require(level.get("LevelName") == EXPECTED_WORLD_NAME, f"level.dat LevelName != '{EXPECTED_WORLD_NAME}'")
    require("file/skyblock_serie" in level.get("DataPacks", {}).get("Enabled", []), "Datapack file/skyblock_serie not enabled in level.dat")
    require(level.get("GameType") == 0, "level.dat GameType must be 0 (Survival)")
    require(level.get("allowCommands") == 1, "level.dat allowCommands must be 1")
    require(level.get("difficulty_settings", {}).get("hardcore") == 0, "level.dat hardcore must be 0")

    wgs = read_nbt_gz(WORLD_DIR / "data" / "minecraft" / "world_gen_settings.dat")
    require(wgs.get("DataVersion") == EXPECTED_DATA_VERSION, "world_gen_settings.dat DataVersion mismatch")
    dims = wgs.get("data", {}).get("dimensions", {})
    for dname in ("minecraft:overworld", "minecraft:the_nether"):
        gen = dims.get(dname, {}).get("generator", {})
        require(gen.get("type") == "minecraft:flat", f"{dname} must use minecraft:flat generator")
        layers = gen.get("settings", {}).get("layers", [])
        require(len(layers) == 1 and layers[0].get("block") == "minecraft:air", f"{dname} must be air void")
    end_gen = dims.get("minecraft:the_end", {}).get("generator", {})
    require(end_gen.get("type") == "minecraft:noise", "minecraft:the_end must use minecraft:noise generator")

    gr = read_nbt_gz(WORLD_DIR / "data" / "minecraft" / "game_rules.dat")
    require(gr.get("DataVersion") == EXPECTED_DATA_VERSION, "game_rules.dat DataVersion mismatch")
    gr_data = gr.get("data", {})
    require(gr_data.get("minecraft:keep_inventory") == 0, "minecraft:keep_inventory must be 0")
    require(gr_data.get("minecraft:respawn_radius") == 0, "minecraft:respawn_radius must be 0")
    require(gr_data.get("minecraft:command_block_output") == 0, "minecraft:command_block_output must be 0")

    # 3. pack.mcmeta & folder naming
    pack_meta = json.loads((DP_DIR / "pack.mcmeta").read_text(encoding="utf-8"))
    pack = pack_meta.get("pack", {})
    require(pack.get("min_format") == EXPECTED_PACK_FORMAT, f"pack.mcmeta min_format != {EXPECTED_PACK_FORMAT}")
    require(pack.get("max_format") == EXPECTED_PACK_FORMAT, f"pack.mcmeta max_format != {EXPECTED_PACK_FORMAT}")

    for legacy in ("functions", "advancements", "loot_tables"):
        for found in DATA_DIR.rglob(legacy):
            if found.is_dir():
                errors.append(f"Legacy plural folder found: {found}")

    # 4. Validate all JSON files
    json_count = 0
    for jf in DP_DIR.rglob("*.json"):
        json_count += 1
        try:
            obj = json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON {jf}: {exc}")
            continue
        if "advancement" in jf.parts and isinstance(obj, dict):
            icon = obj.get("display", {}).get("icon", {})
            require("item" not in icon, f"Legacy icon.item found in {jf}; use icon.id")
        if "loot_table" in jf.parts:
            def _walk_lt(node: Any, path_str: str) -> None:
                if isinstance(node, dict):
                    if ("min" in node or "max" in node) and "type" not in node:
                        errors.append(f"Untyped number provider in {jf.name} at {path_str}: {node}")
                    for k, v in node.items():
                        _walk_lt(v, f"{path_str}.{k}")
                elif isinstance(node, list):
                    for idx, v in enumerate(node):
                        _walk_lt(v, f"{path_str}[{idx}]")
            _walk_lt(obj, "$")

    # 5. Static audit of all .mcfunction files
    fn_files = sorted(SB_FN.rglob("*.mcfunction"))
    require(len(fn_files) > 0, "No .mcfunction files found")
    fn_call_re = re.compile(r"\bfunction\s+skyblock:([a-z0-9_/]+)")
    loot_re = re.compile(r"skyblock:chests/([a-z0-9_]+)")
    forbidden_re = [
        (re.compile(r"\bclickEvent\b"), "legacy clickEvent (use click_event)"),
        (re.compile(r"\bhoverEvent\b"), "legacy hoverEvent (use hover_event)"),
        (re.compile(r"\bCount\s*:"), "legacy Count: (use count:)"),
        (re.compile(r"\bkeepInventory\b"), "legacy camelCase gamerule keepInventory"),
        (re.compile(r"\bspawnRadius\b"), "legacy camelCase gamerule spawnRadius"),
        (re.compile(r"\bcommandBlockOutput\b"), "legacy camelCase gamerule commandBlockOutput"),
        (re.compile(r"\brun\s+(if|unless|as|at|in|positioned|rotated|store)\b"), "invalid 'run <execute-subcommand>' syntax"),
        (re.compile(r"CustomName\s*:\s*'"), "legacy JSON-string CustomName (use SNBT compound)"),
        (re.compile(r"\btime\s+query\s+day\b"), "forbidden 'time query day' (returns ticks in Horizon 26.4.1; use time query gametime)"),
        (re.compile(r"\bif\s+score\s+@s\s+sb_q\d+\s+matches\s+0\b"), "fragile 'matches 0' on quest score (use 'unless score @s sb_qN matches 1..2')"),
        (re.compile(r"\bif\s+score\s+@s\s+sb_daily_id\b"), "wrong selector '@s sb_daily_id' (use '#daily sb_daily_id')"),
        (re.compile(r"\bProx_Evt_m\b"), "unreadable sidebar label 'Prox_Evt_m' (use Evento_min with display name)"),
        (re.compile(r"\bDay\s+sb_sidebar\b"), "mixed-language sidebar label 'Day sb_sidebar' (use Dia with display name)"),
    ]
    snbt_cmds = ("give ", "tellraw ", "summon ", "setblock ", "title ")
    tellraw_re = re.compile(r"\btellraw\s+\S+\s+(.*)$")
    dispname_re = re.compile(r"\bscoreboard\s+players\s+display\s+name\s+\S+\s+\S+\s+(.*)$")

    for fn_path in fn_files:
        lines = fn_path.read_text(encoding="utf-8").splitlines()
        for idx, raw in enumerate(lines, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("/"):
                errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: leading '/' not allowed in .mcfunction")
            for pat, reason in forbidden_re:
                if pat.search(line):
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: forbidden {reason}")
            for match in fn_call_re.finditer(line):
                target = SB_FN / f"{match.group(1)}.mcfunction"
                if not target.is_file():
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: missing function skyblock:{match.group(1)}")
            for match in loot_re.finditer(line):
                target = SB_LOOT / f"{match.group(1)}.json"
                if not target.is_file():
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: missing loot table skyblock:chests/{match.group(1)}")
            if line.startswith(snbt_cmds) or " run tellraw " in line or " run give " in line or " run summon " in line or " run setblock " in line or " run title " in line:
                bal = check_balanced(line)
                if bal:
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: syntax error ({bal})")
            tm = tellraw_re.search(line)
            if tm:
                try:
                    json.loads(tm.group(1))
                except Exception as exc:
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: invalid tellraw JSON ({exc})")
            dm = dispname_re.search(line)
            if dm:
                try:
                    json.loads(dm.group(1))
                except Exception as exc:
                    errors.append(f"{fn_path.relative_to(SB_FN)}:{idx}: invalid display name JSON ({exc})")

    # 6. Sidebar readability & local save manager checks
    sidebar_txt = (SB_FN / "ui" / "sidebar_update.mcfunction").read_text(encoding="utf-8") if (SB_FN / "ui" / "sidebar_update.mcfunction").is_file() else ""
    load_txt = (SB_FN / "load.mcfunction").read_text(encoding="utf-8") if (SB_FN / "load.mcfunction").is_file() else ""
    combined_hud = load_txt + "\n" + sidebar_txt
    require("Prox. Evento (min)" in combined_hud, "Sidebar must define readable display name 'Prox. Evento (min)'")
    require("scoreboard players reset * sb_sidebar" not in sidebar_txt, "sidebar_update.mcfunction must not reset sb_sidebar every second")
    if (WORLD_DIR / "tools" / "build_skyblock_world.py").is_file():
        require((WORLD_DIR / "tools" / "manage_save.py").is_file(), "Missing tools/manage_save.py for local backup/reset")

    if errors:
        print(f"VALIDATION FAILED with {len(errors)} error(s):")
        for e in errors:
            print(f"  [FAIL] {e}")
        return 1

    print(f"ALL CHECKS PASSED ({checks} structural checks, {json_count} JSON files, {len(fn_files)} .mcfunction files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
