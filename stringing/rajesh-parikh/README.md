# Rajesh Parikh residence — 38.75 kWp terrace: layout (north up) + wiring layout

Version: **v1 (2026-12-18)** · NRG Technologists

62 × Waaree 625 Wp (portrait, raised tables facing south) · 1 × Sungrow 33 kW (SG33CX, 3 MPPT).
Redrawn from the client drawing "TOTAL 62 SOLAR PANELS (38.4 KW)" (`Rajesh-Parikh_client-drawing_received.jpg`,
owner's phone screenshot; north = right side of that screen). Rows numbered from the south:
T1 = 4, T2 = 11, T3 = 6, T4 = 13, T5 = 14, T6 = 14 (east ends in line, 3 ft aisles).

## Deliverables

| File | What it is |
|---|---|
| `Rajesh-Parikh_Wiring-Layout_v1.png` | Layout north-up + 4 strings with + / − ends, row-hop jumpers (J), Y-connectors, WAAREE label corners, MPPT schedule and design check |

## Strings

| String | MPPT | Panels | Ends |
|---|---|---|---|
| S1 | 1 (Y with S2) | T6 cols 1–7 + T5 cols 1–7 (14) | col 7 of T6 / T5 |
| S2 | 1 (Y with S1) | T6 cols 8–14 + T5 cols 8–14 (14) | col 8 of T6 / T5 — + beside S1's +, − beside S1's − |
| S3 | 2 | T3 (6) + T4 (13) = 19 | west ends of T3 / T4 |
| S4 | 3 | T2 (11) + T1 (4) = 15 | east end of T2 / T1 |

Columns are counted from the east end. Voc at 5 °C: 726 / 986 / 778 V (below the 1,000 V standby, 1,100 V max).
MPPT 1 carries 30.2 A Imp — above 26 A on the older SG33CX (slight clipping at peak); Isc 31.9 A ≤ 40 A.

## To confirm

Inverter position (for the 3 home runs and their lengths) · Waaree 625 Wp datasheet (Voc, Isc, β) ·
SG33CX version / current per MPPT · terrace outline on site.

```bash
cd stringing/rajesh-parikh && python3 parikh_wiring.py
```
