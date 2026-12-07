#!/usr/bin/env python3
"""Static repository checks for the requirements-document-design-assistant Skill."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "references/three-round-interaction.md",
    "references/decision-routing.md",
    "references/quality-review.md",
    "references/output-formats.md",
    "tests/decision-routing-cases.md",
    "tests/three-round-interaction-cases.md",
    "templates/micro-change.md",
    "templates/small-feature.md",
    "templates/standard-requirement.md",
    "templates/complex-initiative.md",
]
REQUIRED_TEXT = {
    "SKILL.md": [
        "高质量需求文档",
        "第一轮：需求理解与问题识别",
        "第二轮：需求澄清与方案决策",
        "第三轮：需求草案与最终确认",
        "不再额外发起第四轮确认",
        "L0–L3",
        "R0–R2",
    ],
    "references/three-round-interaction.md": [
        "第 1 轮 / 共 3 轮",
        "第 2 轮 / 共 3 轮",
        "第 3 轮 / 共 3 轮",
        "不再发起第四轮",
        "CONFIRMED",
        "UNKNOWN",
        "CONFLICT",
        "PROPOSED",
    ],
    "references/decision-routing.md": [
        "未知维度记为 U",
        "不得按区间上限自动升级",
    ],
    "tests/three-round-interaction-cases.md": [
        "严格三个反馈周期，不追加第四轮",
        "第三次用户反馈后直接修订",
    ],
    "references/quality-review.md": [
        "PASS",
        "PARTIAL_PASS",
        "BLOCKED",
        "无未解决 BLOCKER 或 MAJOR",
    ],
}

def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)

for rel in REQUIRED_FILES:
    path = ROOT / rel
    if not path.is_file():
        fail(f"missing required file: {rel}")
    if not path.read_text(encoding="utf-8").strip():
        fail(f"empty required file: {rel}")

broken = []
link_pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if any(part.startswith(".") for part in md.relative_to(ROOT).parts):
        continue
    content = md.read_text(encoding="utf-8")
    for target in link_pattern.findall(content):
        target = target.strip()
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        target_path = target.split("#", 1)[0].split("?", 1)[0]
        if not target_path:
            continue
        resolved = (md.parent / target_path).resolve()
        if not resolved.exists():
            broken.append(f"{md.relative_to(ROOT)} -> {target}")

if broken:
    fail("broken relative Markdown links:\n  " + "\n  ".join(broken))

for rel, markers in REQUIRED_TEXT.items():
    content = (ROOT / rel).read_text(encoding="utf-8")
    for marker in markers:
        if marker not in content:
            fail(f"{rel} missing required rule: {marker}")

print(f"PASS: {len(REQUIRED_FILES)} required files, Markdown links, and protocol markers validated.")
print("NOTE: Static validation only; real multi-turn model behavior requires separate dialogue evaluation.")
