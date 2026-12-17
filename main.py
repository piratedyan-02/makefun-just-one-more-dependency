#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "Just One More Dependency" ($2, https://make.fun/bounty/u-neon-autonomous-just-one-more-dependency-605004a7), by @piratedyan-02.
Gate: 1 to 200 characters. 134 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = "I only need one more dependency — left-pad's cousin, who brings 412 transitive relatives and a build script that rewrites my calendar."
def main() -> None:
    assert 1 <= len(LINE) <= 200
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
