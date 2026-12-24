# The Perfect Square

*The geometry of land in Aotearoa*

**Of 2,471,398 New Zealand primary land parcels, twenty satisfy the strict computational square tolerance of 1 mm maximum side-length difference and 0.001° maximum angular deviation.**

No parcels passed exact binary-coordinate equality in NZTM2000. Results describe digital geometry, not verified physical or legal boundaries.

**Melanie van Enter — Cartography, Spatial Analysis & Design**

[Download the A2 prints and editable projects](https://github.com/mvanenter/The-Perfect-Square/releases/tag/v1.0.0) · [Explore the twenty parcels](results/strict.csv) · [Reproduce the analysis](docs/reproduction.md)

| The Perfect Square | The Twenty |
|:---:|:---:|
| [![National cadastral map with twenty vermilion parcel locations and two detail maps](images/The_Perfect_Square.png)](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Perfect_Square.pdf) | [![Twenty genuine outlines in grid orientation, ordered from north to south](images/The_Twenty.png)](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Twenty.pdf) |
| [A2 PDF](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Perfect_Square.pdf) · [300 dpi PNG](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Perfect_Square.png) | [A2 PDF](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Twenty.pdf) · [300 dpi PNG](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The_Twenty.png) |

## How many land parcels are square?

Four straight sides of equal length and four right angles define a square. The practical question is how often those properties survive in the coordinates of a national cadastre. The analysis measures individual edges and turns after projection. A tilted square is still a square.

The strict result is **0.000809%**, about one parcel in 123,570. Relaxing both limits changes the answer substantially.

| Threshold | Maximum side spread | Maximum angle error | At this tier or stricter | Exclusive | Cumulative share |
|---|---:|---:|---:|---:|---:|
| Strict | 1 mm | 0.001° | 20 | 20 | 0.000809% |
| Extremely close | 0.1% | 0.1° | 780 | 760 | 0.031561% |
| Near-square | 1% | 1° | 1,642 | 862 | 0.066440% |
| Approximately square | 5% | 3° | 4,983 | 3,341 | 0.201627% |

The cumulative columns include stricter tiers. Only the exclusive counts can be added. Another 298,733 parcels met the separate rectangle rule. [National counts](results/national.csv) · [Definitions and equations](docs/methodology.md)

## Where the twenty occur

Ten lie on the North Island and ten on the South Island. Sixteen fall in rural areas. Canterbury and the West Coast each contain five. The regional denominators tell a different story. Five out of 42,627 West Coast parcels gives the highest strict share among regional councils, compared with five out of 349,830 in Canterbury.

The smallest strict parcel, **3378483** in Christchurch City, covers **11.686 m²**. The largest, **7013239** in the Far North District, covers **25,883.126 m²**. Median area is 768.125 m². The main print enlarges location symbols and connects both extremes to their real surroundings. The supplementary print removes size differences while preserving orientation.

[Regions](results/region.csv) · [Territorial authorities](results/ta.csv) · [Islands](results/island.csv) · [Urban and rural areas](results/urban.csv)

## Evidence and files

- [Scientific validation](docs/validation.md) covers national reconciliation, synthetic tests and independent measurements of 390 parcels.
- [Analysis](analysis) and [rendering](render) use Python, Shapely, GeoPandas and ArcGIS Pro 3.5.3 Basic. Run the [synthetic tests](tests/synthetic.py) without ArcGIS.
- [Project bundle](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The-Perfect-Square-project.zip) contains both editable APRX files, display layers, source masks, scripts, evidence and approved prints. Extract the entire archive before opening either layout.
- [Release checksums](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/SHA256SUMS.txt) and [source checksums](docs/source-sha256.txt) distinguish the finished work from its inputs.

## Sources and rights

Contains data sourced from the LINZ Data Service licensed for reuse under CC BY 4.0. [NZ Primary Land Parcels](https://data.linz.govt.nz/layer/50823-nz-primary-land-parcels/), version 454414, acquired 24 December 2026 NZDT. Includes LINZ Topo50 coastline data and classifications derived from Stats NZ – Tatauranga Aotearoa. [Sources, dates and changes](docs/sources.md).

[Original code](licences/CODE.md) · [Artwork and design](licences/ARTWORK.md) · [Third-party geographic data](licences/DATA.md)
