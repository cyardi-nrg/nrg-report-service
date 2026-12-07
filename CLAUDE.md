# NRG Technologists — standing rules for solar design work (CLAUDE.md v1.18, 2026-12-07)

The owner is not a coder. These rules come from the owner's corrections on real projects. Follow them on
**every** project, without being told again.

## Raised GI structure on flat terraces (2D, 3D views, videos)
- **One column under each panel row**, never one under each panel. A 2-row table has 2 columns per frame;
  a 3-row table has 3 columns per frame.
- **Rafters 2.5–3 m apart** along a table (owner, 2026-12-07) — never closer, never wider; one leg per row on each
  rafter (e.g. a 3-row table of 8 panels = 4 rafters x 3 legs). Never one rafter or one leg per panel column.
- **No cross bracing / X-bracing / ties** (owner, 2026-12-07) — only on large systems or apartment towers with high
  wind load. A short knee brace at the column head is fine.
- Purlins run along the rows under the top and bottom edge of the panels; base plate under every column.
- Each table gets its own frames. Never join two separate tables into one frame.
- **Every leg stands inside the terrace** (owner, 2026-11-30): where panels overhang the parapet, the end frames move in
  so no column is outside the parapet (or off the cabin / tank top it stands on). Check every leg in the script before
  rendering, and look at the "Structure" view.
- Panels show only a thin edge line. A wide light border round each panel looks like a rafter under every panel.
- All of this is built into the Design Lab 3D viewer (design-lab/worker/viewer/viewer.template.html v2.2,
  worker v1.15.2). Keep it that way when the viewer changes; check the "Structure" view (under the panels).
- Usual tilt 10° facing south (10–12° when asked). Heights are given per block by the owner: use them.
- **Cleaning must be feasible** (owner rule, 2026-11-25): a table is 2 rows deep, at most 3, then a walkway
  (at least 0.6 m) before the next table. A table at a block edge (walkway on one side only) is 2 rows.
- A block behind a cabin may be raised to 3–4 m to clear the cabin's shadow (owner); never put panels under the
  cabin or under the overhang of panels on the cabin top.
- **No table may shade the table behind it** (owner, 2026-11-26): a raised table never stands in front (south) of a
  lower one. Step the heights from south to north so each table's low edge clears the high edge of the table in front
  (December 10 am – 2 pm sun: low edge >= front table's high edge − walkway × 0.84). Show the heights; if they get
  too tall, offer the lower option (keep a strip free behind the cabin instead) with its panel count.

## Drawing the roof
- Always ask/confirm which way north is; use the owner's AutoCAD/SolarEdge lines, not a guess.
- Staircase cabins, lift rooms and other boxes must be **square to the building** (same rotation as the
  building and the panel tables) and measured from the drawing's dashed/solid lines.
- Number blocks from the south (B1 = southmost) unless the owner says otherwise.
- Staircase cabin height is 4 m above the terrace unless the owner gives another height (owner rule, 2026-11-25).
- Use only the area the owner marks; keep the rest of the terrace free.
- 2D drawings show a dotted line where the building ends (under the panels), so the overhang can be seen.
- **Tall buildings in Google satellite lean:** part of the side wall shows next to the roof (a darker or striped band
  on one or two sides). Never read that band as terrace (owner, 2026-11-26). Take roof sizes from the parapet lines,
  check widths against a designer's panel count or a tape measurement, and say which sizes are uncertain.
- A designer's layout (SolarEdge etc.) is only a rough idea, never fixed: work out the best layout from scratch
  (owner rule, 2026-11-25).

## Look of the buildings
- Apartment towers: keep them clean — cream walls, a darker base and corner strips, only one or two stacks of
  windows per wall with split-AC units; never a window everywhere. Use a street-view photo when the owner gives
  one (viewer v2.3 does this for residential buildings of 6+ floors).

## Order of work and deliverables
1. 2D layout first, for approval. 2. Then 3D views (Design Lab viewer look, NRG branding).
3. Then proposal PDF + Gmail draft (owner attaches the PDF). 4. Walk-around video only when asked:
   one 1080p MP4 only, no extra WhatsApp copy unless asked.
- Every file name and file carries a version number (e.g. "Project - 3D v1.2 - 05 top.png"); keep old versions.
- Energy estimate: kWp × 1450 units a year.

## Sizing for apartments (owner rule, 2026-11-25)
- The aim is the **most panels per flat**, not the most panels in total. Every flat gets the **same whole number**
  of panels (2, 3, 4, 5 …): total = flats × panels per flat. Never 162 panels for 50 flats.
- Work out what fits, then step down to the largest multiple of the flat count; show the per-flat number, the kWp per
  flat and the spare places (spare can go to a common meter). Say when a design is only a few panels short of the next
  level per flat, and what would close the gap (overhang 0.5–0.7 m, cabin top, other panel size).
- **Panels stay on the tower whose flats use them** (owner, 2026-11-27): work out panels per flat tower by tower, never
  pooled across towers.
- **Standard comparison on every project: 625 Wp (2382 × 1134 mm) vs 710 Wp (2384 × 1303 mm)** (owner rule,
  2026-11-25). Show both side by side on panels per flat, kWp per flat, total kWp and spare places. Other sizes
  (545 / 620 / 700 Wp) only when the owner or client asks.

## Client pages vs owner-only files (owner rule, 2026-11-24)
- Structure weights, steel quantities, member sizes and any calculations are for the owner only: keep them in the
  owner's private Drive folder / library page, never on client 3D pages, client photo folders or client views.
- Client 3D pages link "Download photos" to a photos-only Drive folder ("3D views (photos)").
- When giving the owner code or files to paste: give full files, never patches; ask for their latest copy
  first; check the new version against the old so nothing is lost.

## Client emails (owner rule, 2026-11-30)
- Every client email shows the approved 2D layout drawing in the body (inline image), plus more drawings: a few 3D views
  (aerial, close-up, structure) inline or attached. Keep each Gmail call under about 3 MB of files; videos go via Drive.
- Client emails combine the project design with NRG's introduction (owner, 2026-11-30), in the layout of the sent
  "Your Solar Rooftop Proposal from NRG Technologists" emails (blue header with the NRG logo, summary table):
  project summary + 2D + 3D views; "Choose experience. Choose reliability."; since 1985, Dr. Narendra Yardi (PhD, IIT Bombay), Mr. Chaitanya Yardi
  (M.S., Texas A&M); clients L&T, ONGC, Schneider Electric, ABB, Ultratech; "What makes NRG different"; links to the
  brochure, presentation video, "Why choose NRG?", project and drone videos (as in the sent CPPL email, May 2024).
- **Email look** (owner, 2026-11-30): polished HTML (navy header with **the owner's NRG logo** (design-lab/worker/viewer/
  nrg-logo.png) on a white rounded tile at about 76 px, key-figure tiles, a "Next step" box, NRG tiles, link buttons). The owner's name and signature block (Chaitanya Yardi, Director (Marketing), phones,
  website) sit inside the HTML; create the draft with includeSignature false so no second signature is added.
  Inline images: the logo plus **one** combined drawings JPG (all drawings in one tall image), never more: Gmail mixed
  up the order of seven inline images. After making the draft, read it back (RAW) and check each cid points to the
  right file. Preview the HTML before making the draft.
  Gmail's draft window drops table-cell backgrounds (owner screenshots, 2026-11-30: white text on white). Put every
  coloured background on a <div> with background-color (never the "background:" shorthand or a gradient), plus
  bgcolor on the cell; never let light text depend on a cell background.
- **Client email subject** (owner, 2026-11-30) says what it is and who it is from, and leads with the benefit, e.g.
  "Save ₹37 lakh every year with solar | 3D solar design for Modern Food Products, GIDC Makarpura by NRG Solar".
  Apartments: lead with the per-flat benefit (e.g. "5 panels per flat"). The short "<Project>, <Area>" subject is only
  for internal emails to the team (see Sharing with the team).
- **The first email is drawings only** (owner, 2026-11-30): a preliminary design for review. Show estimated savings per
  year, but no payback, IRR, EMI or loan figures and no proposal / quotation. Ask to meet and review the layout; the
  detailed proposal (with payback) follows once the design is final.

## Sharing with the team (owner rule, 2026-11-25)
- Share the project's Google Drive folder (view only) with the email id the owner names, e.g. sales1@nrgtechnologists.com.
- Team email subject is "<Project name>, <Area>", e.g. "Breeze O, Kalali" (client emails: see Client email subject). The email gives the size, panels per flat,
  units a year, the Drive folder link, the "3D views (photos)" folder and the 3D page link; never structure calculations.
- Tell the owner that a 3D page (claude.ai link) opens for others only after the owner shares it from the page's Share menu.
