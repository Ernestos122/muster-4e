#!/usr/bin/env python3
"""Build complete copies of scans that had pages missing, by inserting the pages found elsewhere.
Pages are copied as they are (no re-encoding). Usage: python3 -I scripts/collate.py <uploads dir> <out dir> <work dir>"""
import sys, subprocess, pathlib
import pikepdf, img2pdf
up, out, work = (pathlib.Path(a) for a in sys.argv[1:4])
out.mkdir(exist_ok=True); work.mkdir(exist_ok=True)

def photo_pdf(pngs, like, name):
    """Photographs -> one PDF page each, fitted inside the page size of the scan they join."""
    with pikepdf.open(like) as p:
        box = p.pages[0].mediabox; size = (float(box[2]) - float(box[0]), float(box[3]) - float(box[1]))
    jpgs = []
    for i, png in enumerate(pngs):
        j = work / f"{name}-{i}.jpg"
        subprocess.run(["convert", str(png), "-auto-orient", "-quality", "88", str(j)], check=True)
        jpgs.append(str(j))
    target = work / f"{name}.pdf"
    layout = img2pdf.get_layout_fun(pagesize=size, fit=img2pdf.FitMode.into)
    target.write_bytes(img2pdf.convert(jpgs, layout_fun=layout))
    return target

def build(target, parts, marks, title):
    """parts: list of (pdf path, first page, last page), 1-based inclusive. marks: {output page: bookmark text}."""
    dst = pikepdf.new(); opened = {}
    for path, a, b in parts:
        src = opened.setdefault(str(path), pikepdf.open(path))
        for n in range(a, b + 1):
            dst.pages.append(src.pages[n - 1])
    with dst.open_outline() as ol:
        for page, text in sorted(marks.items()):
            ol.root.append(pikepdf.OutlineItem(text, page - 1))
    dst.docinfo["/Title"] = title
    dst.save(out / target)
    print(f"{target}: {len(dst.pages)} pages")

eldar = up / "Warhammer_40k_-_Codex_-_Eldar.pdf"
ph = photo_pdf([up / "ea97cd9c-image.png", up / "0bdfb860-image.png"], eldar, "eldar-p36-37")
build("Codex Eldar 3rd ed complete.pdf", [(eldar, 1, 35), (ph, 1, 2), (eldar, 36, 46)],
      {36: "Printed p. 36 (photograph, inserted)", 37: "Printed p. 37 (photograph, inserted)"}, "Codex Eldar (3rd edition), complete")

de1, de2 = up / "Warhammer_40k_-_Codex_-_Dark_Eldar.pdf", up / "Download_-_MEGA_Dark_eldar.pdf"
build("Codex Dark Eldar 1998 with pp 36-39 from 2nd printing.pdf", [(de1, 1, 35), (de2, 39, 42), (de1, 36, 44)],
      {36: "Printed pp. 36-39 (inserted from the second printing, 2001)", 40: "Printed p. 40 (1998 printing resumes)"},
      "Codex Dark Eldar (1998 printing; pp. 36-39 from the 2001 second printing)")

dh1, dh2 = up / "f491f528-Warhammer_40k_-_Codex_-_Daemon_Hunters.pdf", up / "codex_daemonhunters_3rd.pdf"
build("Codex Daemonhunters complete.pdf", [(dh1, 1, 16), (dh2, 17, 17), (dh1, 17, 66)],
      {17: "Printed p. 16 (inserted from the second scan)"}, "Codex Daemonhunters, complete")
