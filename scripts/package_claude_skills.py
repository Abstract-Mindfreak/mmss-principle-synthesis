#!/usr/bin/env python3
"""Build upload-ready Claude ZIPs for every skill in the repository."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
OUTPUT = ROOT / "downloads" / "claude"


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


def index_text(packages: tuple[Package, ...], language: str) -> str:
    if language == "ru":
        title = "# ZIP-пакеты скиллов для Claude"
        intro = (
            "Загрузите ZIP нужного скилла через **Customize → Skills → Create skill → Upload a skill**. "
            "В каждом архиве в корне находится папка скилла и все файлы из его каталога в `skills/`. "
            "Ссылка на репозиторий или raw-файл сама по себе не устанавливает скилл. "
            "Необязательно включать все установленные скиллы одновременно."
        )
        headers = "| Скилл | Версия | Архив для загрузки |\n| --- | --- | --- |"
        action = "Скачать ZIP"
    else:
        title = "# Claude skill ZIP packages"
        intro = (
            "Upload the ZIP for each skill you want through **Customize → Skills → Create skill → Upload a skill**. "
            "Each archive contains the skill folder at its root and all files in that skill's `skills/` directory. "
            "A repository or raw-file URL does not install a skill by itself. "
            "You do not need to enable every installed skill at once."
        )
        headers = "| Skill | Version | Upload archive |\n| --- | --- | --- |"
        action = "Download ZIP"
    rows = [f"| `{p.name}` | {p.version} | [{action}]({p.archive_name}) |" for p in packages]
    return "\n".join((title, "", intro, "", headers, *rows, ""))


def expected_indexes(packages: tuple[Package, ...]) -> dict[Path, str]:
    return {
        OUTPUT / "README.md": index_text(packages, "en"),
        OUTPUT / "README.ru.md": index_text(packages, "ru"),
    }


def build(packages: tuple[Package, ...]) -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for package in packages:
        archive_path = OUTPUT / package.archive_name
        with ZipFile(archive_path, "w") as archive:
            for member, content in archive_members(package).items():
                info = ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, content)
        print(f"Created {archive_path.relative_to(ROOT)}")
    for path, content in expected_indexes(packages).items():
        path.write_text(content, encoding="utf-8", newline="\n")
        print(f"Updated {path.relative_to(ROOT)}")


def check(packages: tuple[Package, ...]) -> bool:
    errors: list[str] = []
    expected_names = {package.archive_name for package in packages}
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
    for path, expected in expected_indexes(packages).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != expected:
            errors.append(f"{path.relative_to(ROOT)}: download index is missing or stale")
    if errors:
        print("Claude ZIP check failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return False
    print(f"Claude ZIP check passed: {len(packages)} archives and both indexes match skill sources.")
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
