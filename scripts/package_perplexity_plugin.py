#!/usr/bin/env python3
"""Build and validate the Perplexity Computer MMSS Skill Suite plugin."""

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
PLUGIN_ROOT = ROOT / "plugins" / "perplexity" / PLUGIN_NAME
ARCHIVE = ROOT / "downloads" / "perplexity" / f"{PLUGIN_NAME}-{PLUGIN_VERSION}.zip"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
MAX_SKILLS = 32
MAX_FILES = 100
MAX_UNCOMPRESSED_BYTES = 20 * 1024 * 1024
MAX_COMPRESSED_BYTES = 20 * 1024 * 1024


def plugin_manifest() -> dict:
    return {
        "$schema": SCHEMA,
        "name": PLUGIN_NAME,
        "version": PLUGIN_VERSION,
        "description": "A skills-only bundle of 30 MMSS and companion skills for Perplexity Computer.",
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
        "README.md": (ROOT / "downloads" / "perplexity" / "README.md").read_bytes(),
    }
    for skill in skill_dirs():
        for source in sorted(skill.rglob("*")):
            if source.is_file():
                relative = source.relative_to(ROOT / "skills").as_posix()
                files[f"skills/{relative}"] = plugin_skill_content(source.read_bytes())
    return files


def skill_description(frontmatter: str) -> tuple[str | None, str | None]:
    name_match = re.search(r"(?m)^name:\s*([^\s#]+)\s*$", frontmatter)
    desc_match = re.search(r"(?m)^description:\s*(.*)$", frontmatter)
    if not desc_match:
        return name_match.group(1) if name_match else None, None

    first = desc_match.group(1).strip()
    if first in {">", ">-", ">+", "|", "|-", "|+"}:
        lines: list[str] = []
        after_description = frontmatter[desc_match.end():].splitlines()
        for line in after_description:
            if line and not line[0].isspace():
                break
            if line.strip():
                lines.append(line.strip())
        description = " ".join(lines)
    else:
        description = first.strip("\"'")
    return name_match.group(1) if name_match else None, description


def skill_names_in(files: dict[str, bytes]) -> set[str]:
    names: set[str] = set()
    for path, content in files.items():
        if path.startswith("skills/") and path.endswith("/SKILL.md"):
            text = content.decode("utf-8").replace("\r\n", "\n")
            match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
            if match:
                name, _ = skill_description(match.group(1))
                if name:
                    names.add(name)
    return names


def validate_files(files: dict[str, bytes]) -> list[str]:
    errors: list[str] = []
    try:
        manifest = json.loads(files["plugin.json"])
    except (KeyError, json.JSONDecodeError) as error:
        return [f"Invalid plugin manifest: {error}"]

    if not isinstance(manifest.get("name"), str) or not manifest["name"].strip():
        errors.append("plugin.json must include a non-empty name.")
    description = manifest.get("description", "")
    if not isinstance(description, str) or len(description) > 1024:
        errors.append("Plugin description must be a string of at most 1,024 characters.")
    if manifest.get("$schema") != SCHEMA:
        errors.append("plugin.json must declare the Agent Plugins 1.0 schema.")
    if manifest.get("name") != PLUGIN_NAME or manifest.get("version") != PLUGIN_VERSION:
        errors.append("Plugin identity or version does not match the package name.")

    skill_names: set[str] = set()
    skill_count = 0
    uncompressed_size = 0
    for path, content in files.items():
        pure = PurePosixPath(path)
        if pure.is_absolute() or ".." in pure.parts:
            errors.append(f"Unsafe archive path: {path}")
            continue
        uncompressed_size += len(content)
        if path.startswith("skills/") and path.endswith("/SKILL.md"):
            skill_count += 1
            try:
                text = content.decode("utf-8").replace("\r\n", "\n")
            except UnicodeDecodeError:
                errors.append(f"Skill is not UTF-8: {path}")
                continue
            match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
            if not match:
                errors.append(f"Skill has malformed or missing YAML frontmatter: {path}")
                continue
            skill_name, skill_desc = skill_description(match.group(1))
            expected_name = pure.parts[1]
            if skill_name != expected_name:
                errors.append(f"Skill name does not match its directory: {path}")
            if not skill_name or len(skill_name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_name):
                errors.append(f"Skill name violates Perplexity's naming rules: {path}")
            if not skill_desc:
                errors.append(f"Skill description is missing: {path}")
            elif len(skill_desc) > 1024:
                errors.append(f"Skill description exceeds 1,024 characters ({len(skill_desc)}): {path}")
            if skill_name in skill_names:
                errors.append(f"Duplicate skill name: {skill_name}")
            if skill_name:
                skill_names.add(skill_name)

    if skill_count != 30:
        errors.append(f"Expected 30 skills, found {skill_count}.")
    if skill_count > MAX_SKILLS:
        errors.append(f"Perplexity supports at most {MAX_SKILLS} skills per plugin.")
    if len(files) > MAX_FILES:
        errors.append(f"Perplexity supports at most {MAX_FILES} files per plugin; found {len(files)}.")
    if uncompressed_size > MAX_UNCOMPRESSED_BYTES:
        errors.append(f"Uncompressed plugin exceeds 20 MiB ({uncompressed_size} bytes).")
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
                archive.write(source, source.relative_to(PLUGIN_ROOT).as_posix())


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
            errors.append("Generated Perplexity plugin source is out of date; rebuild it.")
    else:
        errors.append("Generated Perplexity plugin source is missing; build it first.")

    if ARCHIVE.exists():
        if ARCHIVE.stat().st_size > MAX_COMPRESSED_BYTES:
            errors.append(f"Compressed plugin ZIP exceeds 20 MiB ({ARCHIVE.stat().st_size} bytes).")
        with zipfile.ZipFile(ARCHIVE) as archive:
            archive_files = {
                name: archive.read(name)
                for name in archive.namelist()
                if not name.endswith("/")
            }
        if archive_files != expected:
            errors.append("Perplexity plugin ZIP contents are out of date or malformed.")
        errors.extend(validate_files(archive_files))
    else:
        errors.append("Perplexity plugin ZIP is missing; build it first.")

    if errors:
        print("Perplexity plugin check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return False
    print(f"Perplexity plugin source and ZIP verified: {len(skill_names_in(expected))} skills, {len(expected)} files.")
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
