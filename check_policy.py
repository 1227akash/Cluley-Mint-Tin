"""Check the static page and deployment policy without third-party packages."""
from pathlib import Path
import hashlib
import base64
import re

root = Path(__file__).resolve().parent
html = (root / "index.html").read_text(encoding="utf-8")
headers = (root / "_headers").read_text(encoding="utf-8")
policy = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html)[1]
assert "Content-Security-Policy: " + policy + "; frame-ancestors 'none'" in headers
assert "unsafe-" not in policy
directives = dict(part.split(" ", 1) for part in policy.split("; "))
for name in ("default-src", "base-uri", "form-action", "connect-src", "object-src", "frame-src"):
    assert directives[name] == "'none'", name
for tag in ("script", "style"):
    blocks = re.findall(f"<{tag}>(.*?)</{tag}>", html, re.S)
    assert blocks
    digests = [base64.b64encode(hashlib.sha384(block.encode()).digest()).decode()
               for block in blocks]
    assert directives[tag + "-src"] == " ".join("'sha384-" + v + "'" for v in digests), tag
assert not re.search(r'<script\s+[^>]*src=', html, re.I)
assert ".innerHTML" not in html
print("Page hashes and deployment policy match.")
