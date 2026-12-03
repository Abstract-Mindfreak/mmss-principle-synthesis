#!/usr/bin/env python3
"""Build upload-ready Claude ZIPs for every skill in the repository."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
OUTPUT = ROOT / "downloads" / "claude"
PLUGIN_NAME = "mmss-skill-suite"
PLUGIN_VERSION = "0.1.0"
PLUGIN_ROOT = ROOT / "plugins" / "claude" / PLUGIN_NAME
PLUGIN_ARCHIVE = f"{PLUGIN_NAME}-{PLUGIN_VERSION}.zip"


def plugin_manifest() -> bytes:
    manifest = {
        "name": PLUGIN_NAME,
        "displayName": "MMSS Skill Suite",
        "version": PLUGIN_VERSION,
        "description": "The repository's 30 skills, bundled as separate Claude plugin skills.",
        "author": {
            "name": "Andrey Mundrievskiy",
            "url": "https://github.com/Abstract-Mindfreak",
        },
        "license": "MIT",
    }
    return (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def plugin_readme() -> bytes:
    text = """# MMSS Skill Suite for Claude

This Claude plugin bundles all 30 skill packages from the MMSS Principle Synthesis repository as separate skills. It preserves each original `SKILL.md` and every companion file in that skill's directory; the skills are not merged into one instruction file.

## Install in Claude chat, desktop, or Cowork

In Claude, open **Plugins** (or **Customize → Plugins** in the older interface), choose **Add → Upload plugin**, and select `mmss-skill-suite-0.1.0.zip`. The plugin is added to the signed-in Claude account. Skill availability depends on the features enabled for that account or organization.

## Use the skills

Claude can select a relevant skill from the plugin when its description matches the task. In Claude Code, plugin skills use the `/mmss-skill-suite:<skill-name>` command namespace. The full skill instructions are loaded when used; skill names and descriptions remain available to Claude for matching.

This plugin contains instruction files only. It does not grant access to Yandex Metrica, websites, or other services. Configure a suitable connector or provide approved source data separately. Review the skills and their sources before enabling them.

Source: https://github.com/Abstract-Mindfreak/mmss-principle-synthesis
"""
    return text.encode("utf-8")


@dataclass(frozen=True)
class Package:
    name: str
    version: str
    files: tuple[Path, ...]

    @property
    def archive_name(self) -> str:
        return f"{self.name}-{self.version}.zip"


def discover_packages() -> tuple[Package, ...]:
    packages: list[Package] = []
    for skill_file in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
        text = skill_file.read_text(encoding="utf-8")
        name_match = re.search(r"(?m)^name:\s*['\"]?([^'\"\r\n]+)", text)
        version_match = re.search(r"(?m)^  version:\s*['\"]?([^'\"\s]+)", text)
        if not name_match or not version_match:
            raise ValueError(f"missing name or metadata.version in {skill_file.relative_to(ROOT)}")
        name = name_match.group(1).strip()
        version = version_match.group(1).strip()
        if name != skill_file.parent.name:
            raise ValueError(f"skill name does not match directory: {skill_file.relative_to(ROOT)}")
        files = tuple(sorted(path for path in skill_file.parent.rglob("*") if path.is_file()))
        packages.append(Package(name=name, version=version, files=files))
    if not packages:
        raise ValueError(f"no skills found under {SKILLS_ROOT}")
    return tuple(packages)


def archive_members(package: Package) -> dict[str, bytes]:
    return {
        f"{package.name}/{path.relative_to(SKILLS_ROOT / package.name).as_posix()}": path.read_bytes()
        for path in package.files
    }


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


def index_text(packages: tuple[Package, ...], language: str) -> str:
    if language == "ru":
        title = "# Пакеты скиллов для Claude"
        intro = (
            "Установите один плагин со всеми 30 скиллами: загрузите ZIP через **Plugins → Add → Upload plugin** "
            "(в старом интерфейсе: **Customize → Plugins**). Каждый навык останется отдельным компонентом. "
            "Индивидуальные ZIP ниже подходят для установки отдельных скиллов через **Customize → Skills → Create skill → Upload a skill**. "
            "Необязательно включать все установленные скиллы одновременно."
        )
        plugin_label = "Единый плагин со всеми 30 скиллами"
        headers = "| Скилл | Версия | Архив для загрузки |\n| --- | --- | --- |"
        action = "Скачать ZIP"
    else:
        title = "# Claude skill packages"
        intro = (
            "Install all 30 skills as one plugin by uploading its ZIP through **Plugins → Add → Upload plugin** "
            "(older interface: **Customize → Plugins**). Every skill remains a separate component. "
            "The individual ZIPs below are for installing selected skills through **Customize → Skills → Create skill → Upload a skill**. "
            "You do not need to enable every installed skill at once."
        )
        plugin_label = "One plugin with all 30 skills"
        headers = "| Skill | Version | Upload archive |\n| --- | --- | --- |"
        action = "Download ZIP"
    rows = [f"| `{p.name}` | {p.version} | [{action}]({p.archive_name}) |" for p in packages]
    plugin_row = f"**[{plugin_label}]({PLUGIN_ARCHIVE})**"
    return "\n".join((title, "", intro, "", plugin_row, "", headers, *rows, ""))


def expected_indexes(packages: tuple[Package, ...]) -> dict[Path, str]:
    return {
        OUTPUT / "README.md": index_text(packages, "en"),
        OUTPUT / "README.ru.md": index_text(packages, "ru"),
    }


def plugin_members(packages: tuple[Package, ...]) -> dict[str, bytes]:
    members = {
        f"{PLUGIN_NAME}/.claude-plugin/plugin.json": plugin_manifest(),
        f"{PLUGIN_NAME}/README.md": plugin_readme(),
        f"{PLUGIN_NAME}/LICENSE": (ROOT / "LICENSE").read_bytes(),
    }
    for package in packages:
        for member, content in archive_members(package).items():
            members[f"{PLUGIN_NAME}/skills/{member}"] = plugin_skill_content(content)
    return members


def write_zip(path: Path, members: dict[str, bytes]) -> None:
    with ZipFile(path, "w") as archive:
        for member, content in members.items():
            info = ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)


def build(packages: tuple[Package, ...]) -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    PLUGIN_ROOT.mkdir(parents=True, exist_ok=True)
    for package in packages:
        archive_path = OUTPUT / package.archive_name
        write_zip(archive_path, archive_members(package))
        print(f"Created {archive_path.relative_to(ROOT)}")
    expected_plugin = plugin_members(packages)
    for member, content in expected_plugin.items():
        output_path = PLUGIN_ROOT / member.removeprefix(f"{PLUGIN_NAME}/")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(content)
    write_zip(OUTPUT / PLUGIN_ARCHIVE, expected_plugin)
    print(f"Created {PLUGIN_ROOT.relative_to(ROOT)} and {PLUGIN_ARCHIVE}")
    for path, content in expected_indexes(packages).items():
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"Updated {path.relative_to(ROOT)}")


def check(packages: tuple[Package, ...]) -> bool:
    errors: list[str] = []
    expected_names = {package.archive_name for package in packages} | {PLUGIN_ARCHIVE}
    actual_names = {path.name for path in OUTPUT.glob("*.zip")} if OUTPUT.is_dir() else set()
    if actual_names != expected_names:
        errors.append(
            f"archive set differs: expected {len(expected_names)} packages, "
            f"found {len(actual_names)}; stale={sorted(actual_names - expected_names)}, "
            f"missing={sorted(expected_names - actual_names)}"
        )
    for package in packages:
        archive_path = OUTPUT / package.archive_name
        if not archive_path.is_file():
            continue
        try:
            with ZipFile(archive_path) as archive:
                expected = archive_members(package)
                if set(archive.namelist()) != set(expected):
                    errors.append(f"{archive_path.relative_to(ROOT)}: unexpected file layout")
                    continue
                for member, content in expected.items():
                    if archive.read(member) != content:
                        errors.append(f"{archive_path.relative_to(ROOT)}: stale file {member}")
        except Exception as exc:
            errors.append(f"{archive_path.relative_to(ROOT)}: cannot read ZIP: {exc}")
    plugin_archive = OUTPUT / PLUGIN_ARCHIVE
    if plugin_archive.is_file():
        expected = plugin_members(packages)
        try:
            with ZipFile(plugin_archive) as archive:
                if set(archive.namelist()) != set(expected):
                    errors.append(f"{plugin_archive.relative_to(ROOT)}: unexpected plugin layout")
                else:
                    for member, content in expected.items():
                        if archive.read(member) != content:
                            errors.append(f"{plugin_archive.relative_to(ROOT)}: stale file {member}")
        except Exception as exc:
            errors.append(f"{plugin_archive.relative_to(ROOT)}: cannot read plugin ZIP: {exc}")
    expected_plugin_files = {
        Path(member).relative_to(PLUGIN_NAME): content
        for member, content in plugin_members(packages).items()
    }
    actual_plugin_files = {
        path.relative_to(PLUGIN_ROOT)
        for path in PLUGIN_ROOT.rglob("*")
        if path.is_file()
    } if PLUGIN_ROOT.is_dir() else set()
    if actual_plugin_files != set(expected_plugin_files):
        errors.append(f"{PLUGIN_ROOT.relative_to(ROOT)}: generated plugin source file set is stale")
    else:
        for relative, content in expected_plugin_files.items():
            if (PLUGIN_ROOT / relative).read_bytes() != content:
                errors.append(f"{PLUGIN_ROOT.relative_to(ROOT)}/{relative.as_posix()}: stale plugin source")
    try:
        manifest = json.loads(plugin_manifest())
        if manifest.get("name") != PLUGIN_NAME or manifest.get("version") != PLUGIN_VERSION:
            errors.append("Claude plugin manifest has an invalid name or version")
    except json.JSONDecodeError as exc:
        errors.append(f"Claude plugin manifest is invalid JSON: {exc}")
    for path, expected in expected_indexes(packages).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != expected:
            errors.append(f"{path.relative_to(ROOT)}: download index is missing or stale")
    if errors:
        print("Claude ZIP check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return False
    print(f"Claude package check passed: {len(packages)} skill ZIPs, one plugin ZIP, plugin source, and both indexes match.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify archives without rewriting them")
    args = parser.parse_args()
    try:
        packages = discover_packages()
    except (OSError, ValueError) as exc:
        print(f"Cannot package Claude skills: {exc}", file=sys.stderr)
        return 1
    if args.check:
        return 0 if check(packages) else 1
    build(packages)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
