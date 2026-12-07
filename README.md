# Executive Portfolio — Everton Teixeira de Souza

Trilingual (EN / PT / ES) executive transformation portfolio: overview, representative solutions, tech stack and 60 cases in AI, analytics, enterprise data platforms, supply chain planning, optimization and governance.

## Structure

- `index.html` — page shell
- `styles.css` — visual style
- `app.js` — rendering, language toggle (PT 🇧🇷 / EN 🇺🇸 / ES 🇪🇸), filters by area and company, case detail pages (`#case-N`)
- `data.js` — **all content**: interface strings (`ui`), overview, tech stack and cases, in English (`en`), Portuguese (`pt`) and Spanish (`es`). A case without `es` falls back to English.

No build step: it is plain HTML, CSS and JavaScript.

## Publish with GitHub Pages

Settings → Pages → Source: *Deploy from a branch* → Branch: `main` / `(root)` → Save.
The site will be available at `https://esouzasp.github.io/executive-portifolio/`.

## Share links (LinkedIn, CV, e-mail)

Each visible case has its own page with a preview image, in three languages:

- `https://esouzasp.github.io/executive-portifolio/cases/<id>.html` (English)
- `…/cases/pt/<id>.html` (Portuguese) · `…/cases/es/<id>.html` (Spanish)

The page shows a proper preview when pasted on LinkedIn or WhatsApp and opens the portfolio with the case modal open. The "Copy link" button inside each case modal copies this link in the current language. `<id>` is the stable `id` of the case in `data.js`.

After changing `data.js`, regenerate pages and images: `python3 tools/build_share.py` (needs node and Pillow).

## Cases list for prompts

`https://esouzasp.github.io/executive-portifolio/cases/` lists every visible case (title, company, area, key result, STAR, tags, URL) with copy buttons per case and "Copy all" in Markdown. Source: `tools/cases_index.html` (copied by `tools/build_share.py`); content comes from `data.js`.

## PDF download

The "Download PDF" button (top right) serves `pdf/Everton-Teixeira-de-Souza-Portfolio-{EN,PT,ES}.pdf`: the whole site with every case open (summary, STAR, tags, link). Regenerate after content changes with `python3 tools/build_pdf.py` (Playwright + Chrome; renders `/?print=1&lang=..`).

## Visit counter

`/counter/` shows visits (Supabase project `planus`, schema `portfolio`). Browsers on the exclusion list are not counted.

## Hidden cases

Cases marked `hidden: true` stay in `data.js` but are not shown on the site. See the list in [HIDDEN_CASES.md](HIDDEN_CASES.md) — regenerate it with `node tools/build-hidden-list.js`.

## Adding a case

Copy one entry inside `cases` in `data.js` and fill in:

| Field | Meaning |
|---|---|
| `a` | area: `ai`, `sc`, `mo`, `ec`, `dp`, `go` |
| `co` | company filter: `rch`, `sam`, `pln`, `early` |
| `org`, `y` | company / client label and year |
| `t`, `s` | title and one-line summary |
| `cx`, `ch`, `ap` | context, challenge, approach |
| `r` | results (list) |
| `m`, `ml` | headline metric and its label (leave `""` if none) |
| `featured` | number = shown in Featured Cases, in this order |
| `hidden` | `true` = kept in the file but not shown |
| `tg` | tags |
