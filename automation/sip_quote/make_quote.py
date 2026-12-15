#!/usr/bin/env python3
"""Generate a personalized SIP Trunk quote PDF from assets/template.docx.

Usage: python3 make_quote.py --name "שם" [--contact "איש קשר"] --phone 05x --email a@b.c --out DIR
Prints the path of the generated PDF.
"""
import argparse, os, shutil, subprocess, sys
import docx

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "assets", "template.docx")


def replace_in_paragraph(p, mapping):
    full = "".join(r.text for r in p.runs)
    if not any(k in full for k in mapping):
        return
    for k, v in mapping.items():
        full = full.replace(k, v)
    if p.runs:
        p.runs[0].text = full
        for r in p.runs[1:]:
            r.text = ""


def walk(container, mapping):
    for p in container.paragraphs:
        replace_in_paragraph(p, mapping)
    for t in getattr(container, "tables", []):
        for row in t.rows:
            for cell in row.cells:
                walk(cell, mapping)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--contact", default="")
    ap.add_argument("--phone", default="")
    ap.add_argument("--email", default="")
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    mapping = {"{{name}}": a.name, "{{contact}}": a.contact or a.name,
               "{{phone}}": a.phone, "{{email}}": a.email}
    d = docx.Document(TEMPLATE)
    walk(d, mapping)
    for s in d.sections:
        for part in (s.header, s.footer, s.first_page_header, s.first_page_footer):
            walk(part, mapping)
    os.makedirs(a.out, exist_ok=True)
    base = f"טופס הזמנה לשירות תקשורת SIP TRUNK - {a.name}".replace("/", "-")
    docx_path = os.path.join(a.out, base + ".docx")
    d.save(docx_path)
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        sys.exit("LibreOffice missing: apt-get install -y libreoffice-writer")
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", a.out, docx_path],
                   check=True, capture_output=True, timeout=180)
    pdf = os.path.join(a.out, base + ".pdf")
    if not os.path.exists(pdf):
        sys.exit("PDF conversion failed")
    print(pdf)


if __name__ == "__main__":
    main()
