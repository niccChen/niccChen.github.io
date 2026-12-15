# Yiyun Chen — personal academic website

A dependency-free static website for GitHub Pages, based on the supplied CV and visual reference.

## Preview

Open `index.html` in a browser, or run `python3 -m http.server 8080` in this folder.

## Portrait

The homepage uses the supplied photo at `assets/portrait-20261130.jpg`. Its round framing is handled in CSS, with the original image preserved.

## Publish on GitHub Pages

1. Create a public repository named `niccChen.github.io` under the `niccChen` account.
2. Upload the **contents** of this folder to the repository root (`index.html`, `style.css`, `.nojekyll`, and `assets/` when populated).
3. Open repository Settings → Pages. Select “Deploy from a branch”, branch `main`, folder `/ (root)`, then Save.
4. After GitHub completes deployment, the expected URL is `https://niccchen.github.io/`.

The address above is a deployment target, not a verified live site. If the repository already exists, merge these files into it rather than replacing unrelated content.

## Content notes

- Research review statuses and results reflect the supplied CV; update them when statuses change.
- The homepage opens with a centered portrait, identity, approved About text, and contact links. Scrolling reveals an unboxed News list and a two-column grid of four category cards (one column on narrow phones). Research and project cards link to independent detail pages.
- Locally hosted DM Sans and Lora typefaces are licensed under the SIL Open Font License; see assets/fonts/.
- The current portrait was supplied by the site owner on November 30, 2026; its half-body framing is applied with CSS.
- No phone number, resume download, invented paper links, or unverified Scholar profile is published.
- All asset references are relative, so the site can also be hosted under a repository subpath.

## Paper links

Public paper resources are linked from the Research cards, the chart benchmark project card, and the corresponding detail pages. EPI-SST uses arXiv:2611.20352. ATSolver, Training-Time Multicalibration, and the chart benchmark use the owner-approved public read-only Drive manuscripts. Clinical / Partial Event Supervision is intentionally not publicly linked.

EPI-SST architecture updated on December 14, 2026 to the AAAI 2027 proceedings version (`model_overview.pdf` from the camera-ready source). A 3200px PNG is used in the homepage, Research card and detail page; the detail image opens the original vector PDF. ATSolver was checked against Figure 1 of its linked manuscript and is already current.

## PDF export

Run `tools/export-pdf.sh` to export every public page into one PDF at `export/Yiyun-Chen-website.pdf` (git-ignored). It needs Google Chrome and the Python `pypdf` package. Print-only styles live in the `@media print` block at the end of `style.css`. In the PDF, links between site pages jump within the document, image links open on https://niccchen.github.io/, and each page has a bookmark.
