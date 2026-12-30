#!/usr/bin/env python3
"""Build the methods paper PDF: pandoc (Markdown to HTML), then WeasyPrint (HTML to PDF).

Run from the repository root:  python3 papers/methods/build_pdf.py OUT.pdf
Needs pandoc on the PATH and the weasyprint Python package.
"""
import pathlib, re, subprocess, sys, tempfile

here = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else here / "methods-paper.pdf").resolve()
src = (here / "methods-paper.md").read_text()
# keep the author block on separate lines
block = ("**Gary Welz**\nNew Media Lab, The Graduate Center, City University of New York\n"
         "ORCID 0009-0005-7806-0892")
assert src.count(block) == 1
src = src.replace(block, block.replace("\n", "\\\n"))
with tempfile.TemporaryDirectory() as tmp:
    md = pathlib.Path(tmp) / "paper.md"
    md.write_text(src)
    html = subprocess.run(
        ["pandoc", str(md), "-f", "markdown-implicit_figures", "-t", "html5", "-s",
         "--metadata", "title=Proof Graphs as Measurements: A Blind, Pre-registered Protocol "
         "for Encoding Informal Proofs", "--metadata", "author=Gary Welz",
         "-c", str(here / "pdf-style.css")],
        check=True, capture_output=True, text=True).stdout
html = re.sub(r'<header id="title-block-header">.*?</header>', "", html, flags=re.S)
import weasyprint
weasyprint.HTML(string=html, base_url=str(here)).write_pdf(str(out))
print(out)
