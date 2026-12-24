#!/usr/bin/env python3
"""Local save backup, restore, and clean reset manager for 'Skyblock Serie'.

Stores snapshots inside `<world_dir>/.backups/` (ignored by Git) so you can
explore and test the entire map freely, then reset cleanly back to Day 1
before recording your series.

Uses Python standard library only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MUTABLE_ITEMS = (
    "level.dat",
    "level.dat_old",
    "session.lock",
    "icon.png",
    "data",
    "dimensions",
    "players",
    "region",
    "entities",
    "poi",
)

SCRIPT_DIR = Path(__file__).resolve().parent
BUILDER_SCRIPT = SCRIPT_DIR / "build_skyblock_world.py"
VALIDATOR_SCRIPT = SCRIPT_DIR / "validate_skyblock.py"


def _timestamp() -> str:
    return dt.datetime.now().strftime("%Y%m%d-%H%M%S")


def _sanitize_name(raw: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9._-]+", "-", raw.strip()).strip("-.")
    if not cleaned:
        raise ValueError("El nombre del respaldo no puede estar vacio.")
    return cleaned


def _dir_size_bytes(path: Path) -> int:
    total = 0
    for item in path.rglob("*"):
        if item.is_file():
            total += item.stat().st_size
    return total


def _format_size(num_bytes: int) -> str:
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _is_world_locked(world_dir: Path) -> bool:
    lock_file = world_dir / "session.lock"
    if not lock_file.is_file():
        return False
    try:
        # On Windows Horizon keeps an exclusive lock on session.lock while the world is open.
        with open(lock_file, "r+b") as f:
            f.read(1)
        return False
    except OSError:
        return True


def _ensure_not_locked(world_dir: Path) -> None:
    if _is_world_locked(world_dir):
        print(
            "[ERROR] El mundo parece estar abierto en Horizon (session.lock bloqueado).\n"
            "Cierra el mundo en Horizon antes de restaurar o reiniciar.",
            file=sys.stderr,
        )
        raise SystemExit(2)


def _backups_dir(world_dir: Path) -> Path:
    return world_dir / ".backups"


def _copy_entry(src: Path, dst: Path) -> None:
    if src.is_dir():
        shutil.copytree(src, dst)
    elif src.is_file():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)


def _remove_entry(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
    elif path.is_file():
        path.unlink()


def create_backup(world_dir: Path, name: str | None = None, note: str = "") -> Path:
    world_dir = world_dir.resolve()
    snap_name = _sanitize_name(name) if name else f"backup-{_timestamp()}"
    bdir = _backups_dir(world_dir)
    target = bdir / snap_name
    if target.exists():
        snap_name = f"{snap_name}-{_timestamp()}"
        target = bdir / snap_name

    target.mkdir(parents=True, exist_ok=True)
    copied: list[str] = []
    for item_name in MUTABLE_ITEMS:
        if item_name == "session.lock":
            continue
        src = world_dir / item_name
        if src.exists():
            _copy_entry(src, target / item_name)
            copied.append(item_name)

    meta = {
        "name": snap_name,
        "created_at": dt.datetime.now().isoformat(timespec="seconds"),
        "note": note,
        "items": copied,
        "size_bytes": _dir_size_bytes(target),
    }
    (target / "backup_meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return target


def list_backups(world_dir: Path) -> int:
    bdir = _backups_dir(world_dir.resolve())
    if not bdir.is_dir():
        print("No hay respaldos locales todavia (.backups/ no existe).")
        return 0
    entries = sorted(p for p in bdir.iterdir() if p.is_dir())
    if not entries:
        print("No hay respaldos locales guardados.")
        return 0
    print(f"Respaldos locales en {bdir}:")
    for p in entries:
        meta_path = p / "backup_meta.json"
        if meta_path.is_file():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            created = meta.get("created_at", "?")
            size = _format_size(int(meta.get("size_bytes", _dir_size_bytes(p))))
            note = meta.get("note", "")
            suffix = f" | {note}" if note else ""
            print(f"  - {p.name} ({created}, {size}){suffix}")
        else:
            print(f"  - {p.name} ({_format_size(_dir_size_bytes(p))})")
    return 0


def restore_backup(world_dir: Path, name: str) -> Path:
    world_dir = world_dir.resolve()
    _ensure_not_locked(world_dir)
    src_snap = _backups_dir(world_dir) / name
    if not src_snap.is_dir():
        raise FileNotFoundError(f"Respaldo no encontrado: {src_snap}")

    safety = create_backup(world_dir, name=f"pre-restore-{_timestamp()}", note=f"Respaldo automatico antes de restaurar {name}")
    for item_name in MUTABLE_ITEMS:
        existing = world_dir / item_name
        if existing.exists():
            _remove_entry(existing)

    for item_name in MUTABLE_ITEMS:
        if item_name == "session.lock":
            continue
        snap_item = src_snap / item_name
        if snap_item.exists():
            _copy_entry(snap_item, world_dir / item_name)
    return safety


def reset_world(world_dir: Path, no_backup: bool = False) -> Path | None:
    world_dir = world_dir.resolve()
    _ensure_not_locked(world_dir)
    safety: Path | None = None
    if not no_backup and any((world_dir / item).exists() for item in MUTABLE_ITEMS):
        safety = create_backup(world_dir, name=f"pre-reset-{_timestamp()}", note="Respaldo automatico antes de reiniciar mundo")

    for item_name in MUTABLE_ITEMS:
        existing = world_dir / item_name
        if existing.exists():
            _remove_entry(existing)

    res_build = subprocess.run(
        [sys.executable, str(BUILDER_SCRIPT), "--output", str(world_dir)],
        check=False,
    )
    if res_build.returncode != 0:
        raise RuntimeError(f"build_skyblock_world.py fallo con codigo {res_build.returncode}")

    res_val = subprocess.run(
        [sys.executable, str(VALIDATOR_SCRIPT), "--world-dir", str(world_dir)],
        check=False,
    )
    if res_val.returncode != 0:
        raise RuntimeError(f"validate_skyblock.py fallo con codigo {res_val.returncode}")
    return safety


def run_self_test() -> int:
    with tempfile.TemporaryDirectory(prefix="skyblock_save_test_") as tmp_str:
        tmp = Path(tmp_str)
        # 1. Build clean world
        res = subprocess.run(
            [sys.executable, str(BUILDER_SCRIPT), "--output", str(tmp)],
            check=False,
            capture_output=True,
            text=True,
        )
        assert res.returncode == 0, f"Build failed: {res.stdout}\n{res.stderr}"

        # Simulate live player progress
        player_file = tmp / "players" / "data" / "tester.dat"
        player_file.parent.mkdir(parents=True, exist_ok=True)
        player_file.write_bytes(b"PROGRESS_V1")

        # 2. Backup
        snap = create_backup(tmp, name="ep0-prueba", note="Prueba automatizada")
        assert snap.is_dir(), "Backup directory was not created"
        assert (snap / "backup_meta.json").is_file(), "backup_meta.json missing"

        # 3. Mutate and restore
        player_file.write_bytes(b"PROGRESS_V2")
        safety_restore = restore_backup(tmp, "ep0-prueba")
        assert safety_restore.is_dir(), "Safety backup before restore missing"
        assert player_file.read_bytes() == b"PROGRESS_V1", "Restore did not bring back original data"

        # 4. Reset world
        safety_reset = reset_world(tmp, no_backup=False)
        assert safety_reset is not None and safety_reset.is_dir(), "Safety backup before reset missing"
        assert not (tmp / "players").exists(), "Reset did not clear players/"
        assert (tmp / "level.dat").is_file(), "Reset did not rebuild level.dat"

    print("SAVE MANAGER SELF-TEST PASSED (backup, restore, reset, safety snapshots)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Gestion local de respaldos y reinicio de Skyblock Serie.")
    parser.add_argument(
        "--world-dir",
        type=Path,
        default=SCRIPT_DIR.parent,
        help="Carpeta del mundo (por defecto la raiz del repositorio).",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_bak = sub.add_parser("backup", help="Crea un respaldo local de tu progreso en .backups/.")
    p_bak.add_argument("name", nargs="?", default=None, help="Nombre opcional del respaldo.")
    p_bak.add_argument("--note", default="", help="Nota opcional para identificar el respaldo.")

    sub.add_parser("list", help="Lista los respaldos locales guardados.")

    p_res = sub.add_parser("restore", help="Restaura un respaldo local existente.")
    p_res.add_argument("name", help="Nombre del respaldo a restaurar.")

    p_rst = sub.add_parser("reset", help="Reinicia el mundo a un Dia 1 limpio (con respaldo automatico).")
    p_rst.add_argument("--no-backup", action="store_true", help="No crear respaldo automatico antes de reiniciar.")

    sub.add_parser("self-test", help="Ejecuta pruebas automatizadas en un directorio temporal.")

    args = parser.parse_args()
    if args.cmd == "self-test":
        return run_self_test()
    if args.cmd == "backup":
        path = create_backup(args.world_dir, name=args.name, note=args.note)
        print(f"Respaldo creado: {path}")
        return 0
    if args.cmd == "list":
        return list_backups(args.world_dir)
    if args.cmd == "restore":
        safety = restore_backup(args.world_dir, args.name)
        print(f"Respaldo '{args.name}' restaurado. Copia de seguridad previa: {safety.name}")
        return 0
    if args.cmd == "reset":
        safety = reset_world(args.world_dir, no_backup=args.no_backup)
        msg = "Mundo reiniciado a Dia 1 limpio."
        if safety is not None:
            msg += f" Copia de seguridad previa: {safety.name}"
        print(msg)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
