# Stock & Detailed BOM — Concept (v1.2, 2026-11-30)

_v1.2: quantity rules — the app's current formulas stay unchanged; SPP sheet formulas only where the app has none; DC cable, MC4, tray, walkway etc. later from the electrical drawing (section 8)._

_v1.1: owner answered the open questions (section 11): one warehouse; reorder levels suggested by the app and set by Mahesh; only Narayan or Rutvi (plus Mahesh and the owner) add non-BOM items to a DC._

**Status:** for the owner's approval. Nothing is built yet.
**Applies to:** NRG SolarConnect app (`nrg-solar-connect-app`) — BOM, Purchase (scan), Stock, Dispatch (DC), Returns.
**People:** Owner (approves this concept and NRG standards) · Mahesh, purchase (confirms new mappings and new items) · Dispatch team (makes DCs).

---

## 1. The two problems we are solving

1. **The BOM is not detailed enough.** The app's industrial BOM bundles many small items into one line
   ("Cable Tray + fittings", "Conduit + fittings + tape", "FRP walkway + clamps", "LA", "Lugs & inverter
   earthing", "Bags, cover, pit lug", "AC lugs", "Rope, carbiner, harness"). The SPP Bill of Material sheet
   lists them one by one. Because the BOM doesn't, the dispatch team types elbows, tees, couplers, saddles,
   screws and so on into every Delivery Challan (DC) by hand.
2. **Invoice names never match our names.** A supplier writes "PVC CONDUIT 25MM HMS BLK 3MTR", Sungrow writes
   "SG100CX-P2". For us these are "Conduit 25 mm Black MMS/HMS" and "Sungrow 100 kW". When a purchase invoice
   is scanned, each line must land on the right stock item. Each DC line must then take stock off that same
   item.

## 2. Three levels of names

| Level | Example | Used in |
|---|---|---|
| **Supplier wording** | "PVC CONDUIT 25MM HMS BLK 3MTR", "SG100CX-P2" | Invoices (endless spellings) |
| **Stock item** (what physically sits in the godown) | Conduit pipe · 25 mm · Black · MMS | Stock, PO, DC, returns |
| **Family / BOM item** (what the engineer plans) | Conduit pipe 25 mm | BOM, estimate |

- Supplier wording links to a stock item through a **translation memory** (section 5).
- A BOM line links to a stock item **at dispatch** (section 6).

## 3. Families and the details that split stock (approved)

A **family** is a kind of item. Only the details in the middle column create separate stock items. The rest
are noted on the purchase line (useful for price history) but never split the stock.

| Family | Details that split stock | Only noted |
|---|---|---|
| Conduit pipe | Size, colour, grade (LMS/MMS/HMS) | Brand, piece length |
| Elbow / tee / coupler / bend | Size, colour | Grade, brand |
| Saddle, screw, grip, cable tie | Size | Brand |
| Cable | Size, cores, colour, copper/aluminium, armoured or not | Brand |
| Panel | Make, wattage, DCR or non-DCR, mono or bifacial | Model code (kept as alias) |
| Inverter | Make, kW | Model code (kept as alias), serial numbers |
| GI pipe | Section (60×40, 40×40, 72×72 …), thickness | Brand |

Families not listed get the same treatment when they first come up. Mahesh proposes the details; the owner
approves.

## 4. NRG standards (approved)

| Use | Conduit & fittings standard |
|---|---|
| Residential | 20 mm **White**, LMS or MMS |
| Commercial & industrial | 25 mm **Black**, MMS |

- The BOM and the purchase order (PO) fill in the standard automatically, so the PO person never has to ask
  which one.
- Buying a non-standard variant is allowed but shows a flag on the PO.
- **Old odd stock** (for example HMS or other colours) stays as separate stock items until it is used up.

## 5. Scanning a purchase invoice: from supplier wording to stock item

For each invoice line:

1. **Remembered?** "This supplier + this wording (or their item code)" has been confirmed before, so it maps
   automatically. No question is asked.
2. **New wording:** the AI reads the line and pulls out the *details*, not just the words.
   "PVC CONDUIT 25MM HMS BLK" becomes family Conduit, 25 mm, Black, HMS. It then proposes the stock item with
   exactly those details.
3. **Mahesh confirms once.** The answer is saved to the translation memory for that supplier, so the
   wording never asks again. If no stock item has those details, Mahesh picks the nearest one or creates a
   new stock item. Only Mahesh (or the owner) can create stock items, so duplicates don't creep in.

Each mapping also stores:

- **Unit conversion:** "1 pc = 3 m", "1 box = 100 nos", "1 coil = 100 m". Stock is always kept in our own
  unit.
- **Model list** (inverters, panels): "SG100CX-P2 = Sungrow 100 kW". This is confirmed once per model; after
  that, every supplier's invoice with that model maps on its own.
- **Serial numbers** (inverters, panels) are read from the invoice into stock. They go out on the DC and later
  feed warranty and service.

This extends what the app already has: other names for each material (aliases) and the material match
queue. The new parts are matching by details instead of by spelling, the per-supplier memory, unit
conversion and the model list.

## 6. Dispatch (DC) and returns: taking stock off

- **The BOM is detailed** (section 8), so every small item is already a BOM line. The DC is made by ticking
  BOM lines. **Nobody types elbows or saddles any more.**
- **Each DC line is tied to a stock item:**
  - one matching variant in stock: picked automatically;
  - several variants: the NRG standard is suggested and can be changed (no first-in-first-out rule, as
    agreed);
  - none in stock: a warning, but the DC still goes out (as today).
- **Items not in the BOM** (72×72 pipe, paint, brush, an extra item asked for by site) are **picked from the
  item list**, not typed, and only **Narayan or Rutvi** (plus Mahesh and the owner) can add them. Only a
  truly new item is typed, and it goes to Mahesh to confirm.
- **Returns** put stock back on the same stock item.
- **Project cost** uses each stock item's average purchase rate (weighted average, already in the app).

## 7. How tightly each kind of item is controlled

The owner's point: controlling the exact stock of small items costs more than the items themselves. So
control is matched to value.

| Kind | Examples | How stock is handled |
|---|---|---|
| **A. Main items** | Panels, inverters, ACDB/DCDB, cable, GI pipe, cable tray, walkway, earthing rods, LA | **Exact.** Purchases in, DCs out, returns back, serials where they apply, reorder alert. Differences are investigated. |
| **B. Small fittings** | Conduit fittings, saddles, screws, grips, cable ties, lugs, MC4, clamps, rivets, sealant | **Approximate.** Purchases add and DCs subtract automatically, at no extra effort. Stock may go below zero without blocking a DC. A recount happens only when the reorder alert fires, or twice a year; the difference is written off as "small-items variance" with no investigation. |
| **C. Consumables** | Paint, brush, thinner, cotton waste, one-off hardware | **No stock.** Charged to the project (or overhead) when bought. Still picked from the item list on the DC, so names stay the same and costs can be grouped. |

Which kind an item belongs to is a setting on the family, which the owner can change later.

## 8. Detailed BOM

- Every bundle line in the industrial BOM is split into its real items, in the same groups and order as the
  SPP Bill of Material sheet. For example, "Conduit + fittings + tape" becomes conduit, tee, elbow, coupling,
  bend, saddle, grip, screw, GI saddle, GI saddle khilla, cable tie and wire tape.
- The residential BOM keeps its items but gets rates, and formulas where fixed counts are used today.
- **Quantity rules (owner, 30 Nov 2026):**
  1. Every formula the app uses today stays exactly as it is. Splitting a bundle line does not change its
     numbers (for example, AC lugs stay 4 + 8 + 12 + 12; bags, covers and pit lugs stay equal to the number
     of pits).
  2. Only where the app has no formula is the SPP Bill of Material 2025 TEMPLATE formula used (for example,
     elbow = conduit m ÷ 4, tray clamp = tray m × 2, U clamp = walkway m × 2/3).
  3. **Later:** DC cable, MC4, Y connectors, cable tray, walkway, conduit, earthing and LA cable, AC cable
     length and safety line are taken from the **electrical drawing** (Design Lab stringing / CEIG set), the
     same way the structure already comes from the Design Lab drawing. The fittings that follow those metres
     update automatically. When no drawing exists, the figures typed on Generate BOM are used, as today.
  The full list is in "NRG - Item Master & BOM Rules v1.1".
- The engineer can add **project-specific items** (for example 72×72 GI pipe) to a BOM from the item list.
  They then flow to the PO and DC like any other line.
- BOM lines name the **family + NRG standard**. The PO and DC resolve that to an actual stock item.

## 8a. Warehouse and reorder levels

- **One warehouse.** All stock is held in one place; there are no site stores. Material at a site counts as
  issued to that project (DC out, return note back).
- **Reorder levels, both ways:** the app suggests a level for each stock item from past usage (average
  monthly use × supplier lead time, plus a margin). Mahesh accepts it or sets his own; his figure always wins.
  The suggestion is refreshed every month and shown next to his figure, so he can see when it has drifted.

## 9. One-time opening stock count

1. The app prints a **stock-take sheet**: every family and every variant we know of, grouped by godown
   shelf or category, with an empty quantity column.
2. The team counts once; Mahesh enters the counts. Each count becomes the opening stock, entered as a
   stock adjustment marked "Opening stock — date".
3. From that day, purchases, DCs, returns and the occasional recount keep it up to date.

## 10. Order of building (after approval)

1. Families and details, NRG standards, the A/B/C kind setting, and the stock-take sheet; then the opening
   count.
2. Detailed BOM: split the bundles, then the small-item quantity table for owner approval, then build it in.
3. DC: pick variants and pick from the item list (no free typing).
4. Invoice scan: details extraction, the per-supplier translation memory, unit conversion, the model list
   and serial numbers; Mahesh's confirmation screen.
5. Recount and write-off for small items; reorder alerts.

Each step is tested on a real project (the BOM, DC and scan of a recent job) before moving to the next.

## 11. Decisions (owner, 30 Nov 2026)

- One warehouse only.
- Reorder levels: the app suggests them, Mahesh sets them (section 8a).
- Items not in the BOM on a DC: only Narayan or Rutvi, plus Mahesh and the owner.
- Mappings and new stock items: confirmed by Mahesh.
- NRG standards: residential 20 mm White LMS/MMS; commercial and industrial 25 mm Black MMS.
- Dispatch: no first-in-first-out; simply reduce stock.
- Old odd stock: kept as separate items until used up.
