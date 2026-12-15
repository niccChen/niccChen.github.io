"""Merge per-page PDFs into one and fix its links.

Links to a page that is in the PDF jump inside the PDF; other local links
(images, figures) point to the live site. Each page also gets a bookmark.

usage: merge_pdf.py <site dir> <out.pdf> <name>=<page.pdf> ...
"""
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, NameObject, NullObject, TextStringObject

LIVE = "https://niccchen.github.io/"

site = Path(sys.argv[1]).resolve()
out = sys.argv[2]
parts = [a.split("=", 1) for a in sys.argv[3:]]

writer = PdfWriter()
start = {}
for name, pdf in parts:
    start[f"{name}.html"] = len(writer.pages)
    reader = PdfReader(pdf)
    writer.append(reader, import_outline=False)
    title = (reader.metadata or {}).get("/Title") or name
    writer.add_outline_item(str(title).split(" | ")[0], start[f"{name}.html"])

jumps = remote = 0
for page in writer.pages:
    for ref in page.get("/Annots") or []:
        annot = ref.get_object()
        action = annot.get("/A")
        if not action or action.get("/S") != "/URI":
            continue
        uri = str(action["/URI"])
        if not uri.startswith("file://"):
            continue
        parts_ = urlsplit(uri)
        rel = Path(unquote(parts_.path)).resolve().relative_to(site).as_posix()
        if rel in start:
            target = writer.pages[start[rel]].indirect_reference
            annot[NameObject("/A")] = DictionaryObject({
                NameObject("/S"): NameObject("/GoTo"),
                NameObject("/D"): ArrayObject([target, NameObject("/XYZ"), NullObject(), NullObject(), NullObject()]),
            })
            jumps += 1
        else:
            url = LIVE + ("" if rel == "." else rel) + (f"?{parts_.query}" if parts_.query else "") + (f"#{parts_.fragment}" if parts_.fragment else "")
            action[NameObject("/URI")] = TextStringObject(url)
            remote += 1

writer.add_metadata({"/Title": "Yiyun (Nicole) Chen — Website", "/Author": "Yiyun (Nicole) Chen"})
writer.page_mode = "/UseOutlines"
with open(out, "wb") as f:
    writer.write(f)
print(f"{len(writer.pages)} pages, {jumps} in-PDF jumps, {remote} links to {LIVE}")
