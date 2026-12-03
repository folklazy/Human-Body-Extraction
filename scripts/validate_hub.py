"""Verify zero broken relative markdown links and zero privacy leaks across the Portfolio Hub."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN = [
    re.compile(r"\.ts\.net\b", re.IGNORECASE),
    re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"/home/[a-zA-Z0-9._-]+/"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY"),
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

def main():
    for p in sorted(ROOT.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        rel = str(p.relative_to(ROOT))
        if rel == "scripts/validate_hub.py":
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for pat in FORBIDDEN:
            assert not pat.search(txt), f"Privacy violation ({pat.pattern}) in {rel}"
        if p.suffix.lower() == ".md":
            for m in LINK_RE.finditer(txt):
                target = m.group(1).split("#")[0].strip()
                if not target or target.startswith(("http://", "https://", "mailto:")):
                    continue
                assert (p.parent / target).resolve().exists(), f"Broken link {target} in {rel}"
    print("Portfolio Hub validation PASSED (0 privacy violations, 0 broken links).")

if __name__ == "__main__":
    main()
