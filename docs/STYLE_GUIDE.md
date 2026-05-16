# Chart Style Guide

Source: `archive/TRANSFER_FILE_V6.md` (style section). Do not invent new conventions; if a
new pattern is needed, write an ADR and update this file.

## Color palette

- **Healthcare-adjusted line (alt deflator):** `#D97757` (warm orange-red)
- **PCE-deflated line:** `#2C3E50` (near-black)
- **Wedge fill between lines:** `#f4cb8a` (warm amber, "orange wedge"), 50% alpha
- **Annotation box border:** `#9a7820` (golden-brown), lw=1.5
- **Annotation box fill:** `#FAE5C5` (similar hue to wedge amber, 50% lighter — halfway
  to white). **Importantly, NOT transparent.** The annotation box must appear *on top of*
  the chart gridlines without any transparency. In matplotlib: `facecolor='#FAE5C5'`,
  `alpha=1.0`, `zorder` higher than gridlines (typically `zorder=5` or above). Do not
  inherit the wedge's 50% alpha.

## Typography

- **Font family:** sans-serif (matplotlib default). Avoid Times / serif fonts.
- **Title:** 14pt bold. **Lead with the number, not the topic.**
  Example: *"Roughly one dollar in ten of Auten–Splinter's bottom-50% real-income gain disappears"*
- **Subtitle:** 10pt italic. Name the mechanism.
- **Panel titles:** 11pt bold. Format: *"Bottom quintile (P0–20) — mostly Medicaid"*
- **Annotations (gap callout):** boxed, top-left of each panel.
  Format: `Gap at 2019: +X.Xpp, Y% of A&S growth`
- **Source line:** 8pt italic, bottom of figure. Always cite FRED codes, KFF EHBS years,
  A&S replication file, BEA / BLS series codes.
- **Sub-caption:** note α value used (default α=0.5), point to sensitivity panel.

## Layout patterns

- **Charts 1 (1988-base) and 2 (2000-base):** 2×2 grid (Q1 / Q2 / Q3 / B50). Each panel
  shows both PCE-deflated and healthcare-adjusted lines, wedge fill between. Common
  y-axis across all 4 panels (typically 90–165 for 1988-base, 95–130 for 2000-base).
- **Chart 3:** 1×2 horizontal split. Left = cumulative growth indexed to 1988=100.
  Right = 5-year MA inflation rate. All 4 price series on each.
- **Chart 4:** stacked bar / area chart of payer-mix evolution for Q1 vs Q3 vs B50,
  1988–2019.

## 1988–1998 KFF segment visual rule (per ADR-0010)

The 1988–1998 KFF segment must be visually distinguished from 1999+ (lighter shading,
dashed line, or annotated band). A reader must see at a glance which segment is
benchmark-and-indicator-constructed.

## v9 chart-change expectation

After Session A (NHEA-indicator fix), Chart 3 right panel (5-yr MA inflation) MUST show
the correct historical shape:

- ~14% in 1988–89
- trough at ~2–3% in 1995–96 (managed-care era)
- peak ~11% in 2002
- drift down to ~4% by 2019

If the shape is wrong post-rebuild, the KFF chain has a bug → back to Session A.
