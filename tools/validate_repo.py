#!/usr/bin/env python3
"""Validate public structure, privacy boundaries, and reusable content contracts."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SELF = Path(__file__).resolve()
MAX_TEXT_BYTES = 500_000

PROMPT_HEADINGS = (
    "## 适用场景",
    "## 所需输入",
    "## 可复制 Prompt",
    "## 输出结构",
    "## 合成示例",
    "## 质量检查",
    "## 使用边界",
)

REQUIRED_PROMPT_META = {"id", "version", "category", "language", "status"}

SENSITIVE_PATTERNS = {
    "macOS absolute user path": re.compile(r"/(?:Users)/[^/\s]+/"),
    "Linux absolute home path": re.compile(r"/(?:home)/[^/\s]+/"),
    "Windows absolute user path": re.compile(r"[A-Za-z]:\\(?:Users)\\", re.I),
    "private key": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "OpenAI-style secret": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "GitHub token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9._~-]{24,}\b", re.I),
    "course identifier": re.compile(r"\b(?:ELEN|ENGM|ENGR)\d{5}\b"),
    "student identifier": re.compile(r"\b(?:student\s*id|学号)\s*[:：]?\s*\d{6,}\b", re.I),
}

EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
ALLOWED_EXAMPLE_DOMAINS = {"example.com", "example.org", "example.net"}
MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], int]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, -1
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return {}, -1

    data: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"\'')
    return data, end


def iter_public_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_symlink():
            files.append(path)
            continue
        if path.is_file():
            files.append(path)
    return sorted(files)


def validate() -> list[str]:
    errors: list[str] = []
    files = iter_public_files()

    if not (ROOT / "prompts").is_dir() or not (ROOT / "skills").is_dir():
        errors.append("Repository must contain prompts/ and skills/ directories.")

    prompt_files = sorted((ROOT / "prompts").glob("*/*.md"))
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))

    if not prompt_files:
        errors.append("No prompt files found under prompts/<category>/.")
    if not skill_files:
        errors.append("No SKILL.md files found under skills/<name>/.")

    for path in files:
        rel = path.relative_to(ROOT)
        if path.is_symlink():
            errors.append(f"Symlink is not allowed in public repository: {rel}")
            continue
        if path.stat().st_size > MAX_TEXT_BYTES:
            errors.append(f"File exceeds {MAX_TEXT_BYTES} bytes: {rel}")

        if path.suffix.lower() not in {".md", ".py", ".txt", ".yaml", ".yml"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"Text file is not valid UTF-8: {rel}")
            continue

        if path.resolve() != SELF:
            for label, pattern in SENSITIVE_PATTERNS.items():
                if pattern.search(text):
                    errors.append(f"Potential {label} in {rel}")

            for match in EMAIL_RE.finditer(text):
                domain = match.group(0).rsplit("@", 1)[1].lower()
                if domain not in ALLOWED_EXAMPLE_DOMAINS:
                    errors.append(f"Potential personal email in {rel}")
                    break

        if path.suffix.lower() == ".md":
            for target in MARKDOWN_LINK_RE.findall(text):
                clean_target = target.strip().split("#", 1)[0]
                if not clean_target or clean_target.startswith(("http://", "https://", "mailto:")):
                    continue
                linked = (path.parent / clean_target).resolve()
                try:
                    linked.relative_to(ROOT)
                except ValueError:
                    errors.append(f"Markdown link escapes repository in {rel}: {target}")
                    continue
                if not linked.exists():
                    errors.append(f"Broken local Markdown link in {rel}: {target}")

    for path in prompt_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        meta, end = parse_frontmatter(text)
        missing_meta = REQUIRED_PROMPT_META - set(meta)
        if end < 0:
            errors.append(f"Invalid frontmatter in {rel}")
        if missing_meta:
            errors.append(f"Missing prompt metadata {sorted(missing_meta)} in {rel}")
        for heading in PROMPT_HEADINGS:
            if heading not in text:
                errors.append(f"Missing heading '{heading}' in {rel}")

    for path in skill_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        meta, end = parse_frontmatter(text)
        expected_name = path.parent.name
        if end < 0:
            errors.append(f"Invalid frontmatter in {rel}")
            continue
        if meta.get("name") != expected_name:
            errors.append(f"Skill name must equal directory name in {rel}")
        skill_name = meta.get("name", "")
        description = meta.get("description", "")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_name):
            errors.append(f"Skill name must use lowercase hyphen-case in {rel}")
        if len(skill_name) > 64:
            errors.append(f"Skill name exceeds 64 characters in {rel}")
        if not description:
            errors.append(f"Skill description is required in {rel}")
        if len(description) > 1024:
            errors.append(f"Skill description exceeds 1024 characters in {rel}")
        if "<" in description or ">" in description:
            errors.append(f"Skill description contains angle brackets in {rel}")
        if re.search(r"(?m)^[ ]{0,3}\[TODO:[^\n]*\][ \t]*$", text):
            errors.append(f"Unfinished TODO placeholder in {rel}")
        extra = set(meta) - {"name", "description"}
        if extra:
            errors.append(f"Unexpected skill frontmatter keys {sorted(extra)} in {rel}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print(f"Validation failed with {len(errors)} issue(s):")
        for item in errors:
            print(f"- {item}")
        return 1

    prompt_count = len(list((ROOT / "prompts").glob("*/*.md")))
    skill_count = len(list((ROOT / "skills").glob("*/SKILL.md")))
    print(f"Validation passed: {prompt_count} prompts, {skill_count} skills, public checks clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
