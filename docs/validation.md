# Validation report · v1.0.0

**20 strict computational squares out of 2,471,398 primary land parcels.** Maximum permitted side spread 1 mm, maximum angle error 0.001°. No exact binary matches in NZTM2000. Results describe digital geometry, not verified physical or legal boundaries.

## Population checks

99 chunks, 2,471,398 distinct LINZ IDs and 460,207 four-corner candidates. No projected invalid geometries. Of 26,331 multipart and 4,502 holed features, 280 appear in both sets. Their union is 30,553.

| Exclusive category | Count |
|---|---:|
| Strict | 20 |
| Extremely close | 760 |
| Near-square | 862 |
| Approximately square | 3,341 |
| Rectangle | 298,733 |
| Other | 2,137,129 |
| Excluded | 30,553 |
| **Total** | **2,471,398** |

Regional, territorial, island and urban/rural totals reconcile separately. Across the 20 qualifiers the largest measured side spread was 0.987793 mm and the largest angular deviation was 0.000984785°.

## Tests and independent measurements

The synthetic suite passed 36 size, translation and rotation combinations, 16 threshold probes, duplicate and redundant vertices, a genuine tiny bend, invalid polygons, holes, multipart geometries, rectangles, rhombuses, trapezoids and concavity. The independent check reread 390 convex quadrilaterals from the source and calculated angles from diagonals using the law of cosines. All four square flags agreed for 20 strict, 72 extreme, 74 near, 75 approximate, 75 rectangle and 74 other examples. This purposive sample uses the same projection library and does not independently check all exclusions, rectangle assignments or surveys.

## Cartography and print

All 20 symbols are centred on representative points within one micrometre, with smaller Westland marks to separate the closest pair. Both inset geometries match their source polygons. North to south gallery order preserves original grid orientation. All four architectural drawings were checked against their recorded classifications. The subtle differences in the near-square are real measurements.

The two A2 portrait pages are 420 × 594 mm, with 4961 × 7016 pixel PNGs at 300 dpi. PDFs use embedded Century Gothic subsets, sRGB profiles and vector elements. National background tiles are losslessly compressed at 300 dpi. Poppler proofs were visually inspected. The two PNGs generated from the publication scripts matched the approved RGB pixels exactly. Source PDF and PNG release files are byte-identical to the approvals.

Open the two APRX files from the extracted project folder in ArcGIS Pro 3.5.3 Basic. The public copies remove local path hints and the inherited template title. The print files are RGB proofs at trim size without bleed or a printer-specific CMYK profile. No physical press proof was performed.

See the repository results/independent.csv, results/audit.csv, results/national.csv and docs/checks.txt for measurements and reconciliation.
