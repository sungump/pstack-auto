#!/usr/bin/env python3
"""Copy upstream pstack (Claude Code build) into ./pstack and make every skill model-invocable.

Usage: python scripts/sync.py <path-to-upstream-claude-code-folder> <repo-root>
Upstream folder is cursor/plugins: harness/pstack/claude-code
"""
import re
import shutil
import sys
from pathlib import Path

FLAG = re.compile(r"^disable-model-invocation:\s*true\s*\n", re.MULTILINE)


def strip_flag(text: str) -> str:
    """Remove the flag only inside the leading YAML frontmatter."""
    if not text.startswith("---"):
        return text
    end = text.find("\n---", 3)
    if end == -1:
        return text
    head, body = text[: end + 1], text[end + 1 :]
    return FLAG.sub("", head) + body


def main() -> int:
    src = Path(sys.argv[1]).resolve()
    root = Path(sys.argv[2]).resolve()
    if not (src / "skills").is_dir():
        print(f"upstream folder has no skills/: {src}", file=sys.stderr)
        return 1
    dst = root / "pstack"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)

    changed = 0
    total = 0
    for skill in sorted(dst.glob("skills/*/SKILL.md")):
        total += 1
        text = skill.read_text(encoding="utf-8")
        new = strip_flag(text)
        if new != text:
            skill.write_text(new, encoding="utf-8")
            changed += 1

    left = [
        str(p.relative_to(dst))
        for p in dst.glob("skills/*/SKILL.md")
        if FLAG.search(p.read_text(encoding="utf-8").split("\n---", 1)[0])
    ]
    print(f"skills: {total}, unlocked: {changed}, still locked: {len(left)}")
    if left:
        print("\n".join(left), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
