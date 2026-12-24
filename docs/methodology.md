# Measuring a digital square

## Population and geometry

The unit is one current primary land parcel in [LINZ layer 50823](https://data.linz.govt.nz/layer/50823-nz-primary-land-parcels/). The published layer separates out road and hydro parcels and excludes pending and historic parcels. Parcel identifiers are not titles, ownership records or household counts.

Only id and geometry enter analysis. The archive stores NZGD2000 coordinates (EPSG:4167) as doubles. Samples showed up to ten decimal places, not a guarantee of accuracy. Pyogrio reads contiguous feature IDs in 25,000-row batches. GeoPandas transforms vertices to NZTM2000 (EPSG:2193) for planar lengths, angles, areas and perimeters. No simplification, snapping, orthogonalisation, parcel repairs or rounding precede measurement. The export is linear MultiPolygon geometry. Curved source primitives cannot be recovered from it.

Validity and exclusion checks apply in the projected plane. Reject invalid, empty, zero-area, multi-component or holed features. A one-part MultiPolygon can qualify. Ignore the repeated closing coordinate, consecutive duplicates and exactly collinear intermediate vertices. A vectorised determinant screen discards only rings with more than four certain turns and no uncertain vertices. Remaining rings receive the exact collinearity test. A tiny nonzero bend remains a corner. Four distinct corners on a valid simple ring are required.

## Equations

For cyclic vertices pᵢ form edge vectors eᵢ = pᵢ₊₁ − pᵢ and lengths Lᵢ = ‖eᵢ‖. The absolute spread Δ is max L − min L in metres. Relative spread is 100Δ / mean L. Opposing extrema matter even if the average is close.

For each vertex the signed turn is atan2(cross(eᵢ₋₁,eᵢ), dot(eᵢ₋₁,eᵢ)). Correct its sign for winding, convert to degrees and subtract from 180° to obtain the interior angle. This retains reflex angles. Use the largest absolute difference from 90°. A square must pass both inclusive tests. The starting corner, winding and grid orientation do not enter the decision.

| Flag | Spread | Maximum angular deviation |
|---|---:|---:|
| strict | Δ ≤ 0.001 m | 0.001° |
| extreme | ≤ 0.1% | 0.1° |
| near | ≤ 1% | 1° |
| approximate | ≤ 5% | 3° |

The first matching row gives the exclusive category. The national CSV also reports each test alone (threshold) and the union through that row (cumulative). The absolute test need not nest inside the percentage tests for very small parcels. In this snapshot the observed threshold and cumulative counts coincide. Percentages use all 2,471,398 rows, including exclusions.

For the binary test, express projected double ordinates as integer ratios, scale to their common power-of-two denominator and evaluate determinants, squared lengths and dot products using Python integers. Require all four squared lengths equal and each adjacent dot product zero. This tests the exact values of exported-and-projected coordinates, not angular equality in longitude and latitude. Reprojection and floating-point representation can break exact equality or collinearity. No projected polygon passed.

## Other shapes and measurements

After square assignment, a rectangle needs maximum angle error ≤ 3°, each opposite pair differing by ≤ 5% of its own mean, and the larger opposite-pair mean divided by the smaller exceeding 205/195. That cutoff corresponds to 5% relative side spread for an ideal rectangle. Remaining eligible shapes are other. Excluded features stay separate.

Store projected area in m², perimeter and sides in m. For quadrilaterals record minimum rotated rectangle dimensions, aspect, area divided by enclosing rectangle area and rectangle orientation counterclockwise from grid east modulo 90°. These diagnostics never establish squareness. Near-square diagram 4973543 has 0.714601% spread and 0.987131° error, independent of its rotation. The gallery applies translation and a positive uniform scale to each outline.

## Geography

Use one projected point on surface per parcel. A boundary intersection gets the alphabetically first matching name, with unmatched points recorded separately. Stats NZ 2025 regional councils and 2026 territorial and urban/rural units are different vintages. Structure-based make_valid applies only to working territorial and urban/rural boundaries. The 100 unmatched urban points remain in the denominator. Rural combines Rural other and Rural settlement. Water classes stay separate.

For island assignment, node Topo50 coastline linework on a 1 m grid and polygonise it. The two largest polygons represent the South and North Islands. Other or offshore includes smaller islands and coastline mismatches. Regional council rankings omit Area Outside Region. The national poster uses the main-island extent with enlarged point symbols. None of these display or assignment decisions changes the national count.

## Interpretation

[LINZ describes variable positional accuracy](https://www.linz.govt.nz/products-services/data/types-linz-data/property-ownership-and-boundary-data/accuracy-digital-cadastre). Digitised record maps can have larger positional errors than survey-derived nodes. Layer metadata gives nominal ranges of 0.1–1 m urban and 1–100 m rural. These ranges describe positioning, not a direct error bound on edge differences. The 1 mm limit is a computational test. Grid distortion, coordinate precision, date of extraction and chosen thresholds all matter. No inference about ownership or legally surveyed boundaries follows.
