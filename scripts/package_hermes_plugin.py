#!/usr/bin/env python3
"""Build and validate the portable Hermes Agent MMSS Skill Suite plugin."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
PLUGIN_NAME = "mmss-skill-suite"
PLUGIN_VERSION = "0.1.0"
PLUGIN_ROOT = ROOT / "plugins" / "hermes" / PLUGIN_NAME
ARCHIVE = ROOT / "downloads" / "hermes" / f"{PLUGIN_NAME}-{PLUGIN_VERSION}.zip"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"


def plugin_manifest() -> dict:
    return {
        "$schema": SCHEMA,
        "name": PLUGIN_NAME,
        "version": PLUGIN_VERSION,
        "description": "The repository's 30 MMSS and companion skills for Hermes Agent.",
        "author": {
            "name": "Andrey Mundrievskiy",
            "url": "https://github.com/Abstract-Mindfreak",
        },
        "homepage": "https://github.com/Abstract-Mindfreak/mmss-principle-synthesis",
        "license": "MIT",
    }


def skill_dirs() -> list[Path]:
    return sorted(
        (path for path in (ROOT / "skills").iterdir() if path.is_dir()),
        key=lambda path: path.name.casefold(),
    )


def plugin_skill_content(content: bytes) -> bytes:
    """Normalize whitespace in bundled copies without changing source skills."""
    try:
        text = content.decode("utf-8").replace("\r\n", "\n")
    except UnicodeDecodeError:
        return content
    lines = [line.rstrip(" \t") for line in text.split("\n")]
    normalized = "\n".join(lines)
    if text.endswith("\n"):
        normalized = normalized.rstrip("\n") + "\n"
    return normalized.encode("utf-8")


def expected_files() -> dict[str, bytes]:
    files: dict[str, bytes] = {
        "plugin.json": (json.dumps(plugin_manifest(), ensure_ascii=False, indent=2) + "\n").encode("utf-8"),
        "LICENSE": (ROOT / "LICENSE").read_bytes(),
        "README.md": (ROOT / "downloads" / "hermes" / "README.md").read_bytes(),
    }
    for skill in skill_dirs():
        for source in sorted(skill.rglob("*")):
            if source.is_file():
                relative = source.relative_to(ROOT / "skills").as_posix()
                files[f"skills/{relative}"] = plugin_skill_content(source.read_bytes())
    return files


def validate_files(files: dict[str, bytes]) -> list[str]:
    errors: list[str] = []
    try:
        manifest = json.loads(files["plugin.json"])
    except (KeyError, json.JSONDecodeError) as error:
        return [f"Invalid plugin manifest: {error}"]

    if manifest.get("$schema") != SCHEMA:
        errors.append("plugin.json must declare the Agent Plugins 1.0 schema.")
    if manifest.get("name") != PLUGIN_NAME or manifest.get("version") != PLUGIN_VERSION:
        errors.append("Plugin identity or version does not match the package name.")
    if manifest.get("license") != "MIT":
        errors.append("Plugin license must match the repository license.")

    skills: set[str] = set()
    for path, content in files.items():
        pure = PurePosixPath(path)
        if pure.is_absolute() or ".." in pure.parts:
            errors.append(f"Unsafe archive path: {path}")
            continue
        if not path.startswith("skills/") or not path.endswith("/SKILL.md"):
            continue
        try:
            text = content.decode("utf-8").replace("\r\n", "\n")
        except UnicodeDecodeError:
            errors.append(f"Skill is not UTF-8: {path}")
            continue
        if len(content) > 1024 * 1024:
            errors.append(f"Skill exceeds 1 MiB: {path}")
        if not text.startswith("---\n"):
            errors.append(f"Skill has no YAML frontmatter: {path}")
            continue
        chunks = text.split("---\n", 2)
        if len(chunks) < 3:
            errors.append(f"Malformed YAML frontmatter: {path}")
            continue
        name_match = re.search(r"(?m)^name:\s*(.+?)\s*$", chunks[1])
        description_match = re.search(r"(?m)^description:\s*(.+?)\s*$", chunks[1])
        expected_name = pure.parts[1]
        if not name_match or name_match.group(1).strip("\"'") != expected_name:
            errors.append(f"Skill name does not match its directory: {path}")
        if not description_match or not description_match.group(1).strip("\"'"):
            errors.append(f"Skill description is missing: {path}")
        if expected_name in skills:
            errors.append(f"Duplicate skill name: {expected_name}")
        skills.add(expected_name)

    if len(skills) != 30:
        errors.append(f"Expected 30 skills, found {len(skills)}.")
    if "LICENSE" not in files or "README.md" not in files:
        errors.append("Plugin LICENSE and README.md are required.")
    return errors


def build() -> None:
    if PLUGIN_ROOT.exists():
        shutil.rmtree(PLUGIN_ROOT)
    PLUGIN_ROOT.mkdir(parents=True)
    files = expected_files()
    for relative, content in files.items():
        target = PLUGIN_ROOT / Path(relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)

    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    if ARCHIVE.exists():
        ARCHIVE.unlink()
    with zipfile.ZipFile(ARCHIVE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for source in sorted(PLUGIN_ROOT.rglob("*")):
            if source.is_file():
                archive.write(source, f"{PLUGIN_NAME}/{source.relative_to(PLUGIN_ROOT).as_posix()}")


def check() -> bool:
    expected = expected_files()
    errors = validate_files(expected)
    if PLUGIN_ROOT.exists():
        actual = {
            path.relative_to(PLUGIN_ROOT).as_posix(): path.read_bytes()
            for path in PLUGIN_ROOT.rglob("*")
            if path.is_file()
        }
        if actual != expected:
            errors.append("Generated Hermes plugin source is out of date; rebuild it.")
    else:
        errors.append("Generated Hermes plugin source is missing; build it first.")

    if ARCHIVE.exists():
        with zipfile.ZipFile(ARCHIVE) as archive:
            archive_files = {
                name.removeprefix(f"{PLUGIN_NAME}/"): archive.read(name)
                for name in archive.namelist()
                if not name.endswith("/")
            }
        if archive_files != expected:
            errors.append("Hermes plugin ZIP contents are out of date or malformed.")
        errors.extend(validate_files(archive_files))
    else:
        errors.append("Hermes plugin ZIP is missing; build it first.")

    if errors:
        print("Hermes plugin check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return False
    print(f"Hermes plugin source and ZIP verified: {len(skill_dirs())} skills.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify generated source and ZIP without writing files.")
    args = parser.parse_args()
    if args.check:
        return 0 if check() else 1
    errors = validate_files(expected_files())
    if errors:
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    build()
    return 0 if check() else 1


if __name__ == "__main__":
    raise SystemExit(main())
