"""Rebuild in a temporary directory and compare pagination and extracted text."""
from pathlib import Path
import re
import subprocess
import tempfile


def pages(path):
    text = subprocess.check_output(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"],
        text=True,
        encoding="utf-8",
    )
    chunks = text.split("\f")
    if chunks[-1].strip():
        raise SystemExit(f"Missing final page delimiter in {path}")
    return [" ".join(chunk.split()) for chunk in chunks[:-1]]


def main():
    paper_dir = Path(__file__).resolve().parents[1] / "paper"
    with tempfile.TemporaryDirectory(prefix="fibonacci-paper-") as temp:
        output = Path(temp)
        subprocess.run(
            ["latexmk", "-gg", "-pdf", "-halt-on-error", "-interaction=nonstopmode",
             f"-outdir={output}", "paper_en.tex"],
            cwd=paper_dir,
            check=True,
        )
        log = (output / "paper_en.log").read_text(encoding="utf-8", errors="replace")
        if re.search(
            r"^!|There were undefined references|(?:Reference|Citation) .* undefined"
            r"|multiply defined|Missing character",
            log,
            flags=re.MULTILINE,
        ):
            raise SystemExit("Unresolved LaTeX diagnostic in rebuilt manuscript")
        published = pages(paper_dir / "paper_en.pdf")
        rebuilt = pages(output / "paper_en.pdf")
        if len(published) != len(rebuilt) or not published:
            raise SystemExit(f"Page count differs: published={len(published)} rebuilt={len(rebuilt)}")
        for n, (old, new) in enumerate(zip(published, rebuilt), start=1):
            if old != new or not old:
                raise SystemExit(f"Extracted text differs, or is empty, on page {n}")
        print(f"PDF rebuilt; pagination and extracted text match on {len(rebuilt)} pages.")


if __name__ == "__main__":
    main()
