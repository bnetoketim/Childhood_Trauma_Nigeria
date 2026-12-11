"""Fail on unapproved tracked file types; not a substitute for disclosure review."""
from pathlib import PurePosixPath
import subprocess

files = subprocess.check_output(["git", "ls-files", "-z"]).decode("utf-8").split("\0")
exact = {".gitignore", ".gitattributes", "README.md", "SECURITY.md",
         "CONTRIBUTING.md", "CHANGELOG.md", "requirements.txt",
         "requirements-table-test.txt", "requirements-table-macos-lock.txt",
         "requirements-figures.txt", "requirements-figures-macos-lock.txt",
         "requirements-r-macos.txt", "code_manifest.csv"}
bad = []
for f in filter(None, files):
    p = PurePosixPath(f)
    allowed = (f in exact or
               (p.parts[0] == "code" and p.suffix in {".R", ".py"}) or
               (p.parts[0] in {"docs", "statistical_analysis"} and p.suffix == ".md") or
               (p.parts[0] == "scripts" and p.suffix in {".sh", ".py"}) or
               (f == "scripts/export_sav_codes.R") or
               (f == ".github/workflows/code-integrity.yml"))
    if not allowed:
        bad.append(f)
if bad:
    raise SystemExit("Unexpected tracked paths: " + ", ".join(bad))
print("Tracked file policy passed. Manual confidentiality review remains required.")
