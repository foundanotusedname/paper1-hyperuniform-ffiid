"""Reproduce the Lean and Python checks, keeping build products out of the release."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import shutil
import re

ROOT = Path(__file__).resolve().parent
def check_paper():
    source = (ROOT / "paper/main.tex").read_text(encoding="utf-8")
    bib = (ROOT / "paper/refs.bib").read_text(encoding="utf-8")
    labels = re.findall(r"\\label\{([^}]+)\}", source)
    refs = set(re.findall(r"\\(?:eqref|ref|pageref)\{([^}]+)\}", source))
    cites = {k.strip() for keys in re.findall(r"\\cite(?:\[[^\]]+\])?\{([^}]+)\}", source)
             for k in keys.split(",")}
    keys = re.findall(r"@\w+\{([^,]+),", bib)
    if len(set(labels)) != len(labels) or refs-set(labels) or set(keys) != cites or len(keys)!=len(cites):
        raise SystemExit(f"Resolve labels or references: {refs-set(labels)} {set(keys)^cites}")
    stack = []
    for match in re.finditer(r"\\(begin|end)\{([^}]+)\}|(?<!\\)([{}])", source):
        kind, env, brace = match.groups()
        if kind == "begin" or brace == "{":
            stack.append(env or "brace")
        elif not stack or stack.pop() != (env or "brace"):
            raise SystemExit(f"Unbalanced LaTeX near character {match.start()}")
    if stack:
        raise SystemExit(f"Unclosed {stack}")
    print(f"PASS {len(keys)} references, {len(labels)} labels, environment and brace checks")
    if "--pdf" in sys.argv:
        with TemporaryDirectory(dir=ROOT) as path:
            directory = Path(path)
            for f in ("main.tex", "refs.bib", "compact.bst"):
                shutil.copyfile(ROOT / "paper" / f, directory / f)
            options = ["-k", "--keep-logs", "--untrusted", "main.tex"]
            build = subprocess.run(["tectonic", "-C", *options], cwd=directory,
                                   capture_output=True, encoding="utf-8", errors="replace")
            if build.returncode != 0:
                subprocess.run(["tectonic", *options], cwd=directory, check=True)
            log = (directory / "main.log").read_text(encoding="utf-8", errors="replace")
            if re.search(r"undefined (references|citations)|(?:Citation|Reference).*undefined|multiply defined", log, re.I):
                raise SystemExit("Unresolved LaTeX references")
            bbl = (directory / "main.bbl").read_text(encoding="utf-8")
            if set(re.findall(r"\\bibitem\{([^}]+)\}", bbl)) != cites:
                raise SystemExit("BibTeX bibliography mismatch")
            for line in log.splitlines():
                if "Overfull" in line or "Warning" in line:
                    print(line)
            shutil.copyfile(directory / "main.pdf", ROOT / "paper/main.pdf")
            print("PASS PDF")

def main():
    if "--paper-only" not in sys.argv:
        subprocess.run([sys.executable, "-X", "utf8", "lean/verify.py"], cwd=ROOT, check=True)
        records = []
        for path in sorted((ROOT / "scripts").glob("*.py")):
            result = subprocess.run([sys.executable, "-X", "utf8", str(path)], cwd=path.parent,
                                    capture_output=True, encoding="utf-8")
            print(path.name, result.returncode)
            if result.returncode:
                raise SystemExit(result.stdout + result.stderr)
            records.append(f"{path.name} exit 0\n{result.stdout}")
        (ROOT / "scripts/verify.log").write_bytes("\n".join(records).encode("utf-8"))
    if "--checks-only" not in sys.argv:
        check_paper()

if __name__ == "__main__":
    main()
