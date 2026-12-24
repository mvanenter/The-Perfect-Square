# Reproduction guide · v1.0.0

Use a clean working directory for every new run. The research used Windows, CPython 3.13.3 and ArcGIS Pro 3.5.3 Basic. No paid extensions or hosted analysis are needed. Use the pinned Python dependencies separately from the ArcGIS Pro Python environment. Enable assertions. Commands below are PowerShell, run from the cloned repository unless specified. The release ZIP contains the same code and results.

## 1. Check the published results without national data

    python -m venv .venv
    $py = (Resolve-Path .venv/Scripts/python.exe).Path
    & $py -m pip install -r requirements.txt
    & $py tests/synthetic.py
    & $py tests/results.py

The first command group tests the geometry rules. The results test checks totals, measurements and geographic reconciliation. For file integrity, download the release files and SHA256SUMS.txt together. Run sha256sum -c SHA256SUMS.txt in a shell with GNU coreutils or compare Get-FileHash -Algorithm SHA256 against each row.

## 2. Open or regenerate the posters

Extract the [project ZIP](https://github.com/mvanenter/The-Perfect-Square/releases/download/v1.0.0/The-Perfect-Square-project.zip) to a local folder. Keep its structure. Open either APRX and choose Catalog → Project → Layouts. The map project has three live frames. The supplementary layout contains graphic line segments and labels. Use Century Gothic Regular and Bold. The leaders and scale bars are static layout graphics. Update them if moving a frame or changing its scale.

Run the following from the extracted project root. The first command inspects the delivered prints and source positions. Use a separate new build folder for regeneration. Define $py as above and set $pro to the Python executable of the installed ArcGIS Pro environment. Do not use the Pro environment for the imaging packages.

    & $py render/validate.py
    $build = New-Item -ItemType Directory ../square-rebuild -ErrorAction Stop
    Copy-Item inputs,assets,evidence,render,The_Perfect_Square.aprx -Recurse -Destination $build.FullName
    Set-Location $build.FullName
    New-Item -ItemType Directory temp,print | Out-Null
    $env:TEMP = (Resolve-Path temp).Path
    $env:TMP = $env:TEMP
    $env:PYTHONUTF8 = '1'
    $env:MPLCONFIGDIR = $env:TEMP
    & $py render/tone.py
    & $pro render/plates.py 01
    & $pro render/credit.py
    & $py render/profile.py
    & $py render/validate.py

The published APRX supplies the NZTM map template. A fresh copy is stripped and rebuilt, producing two *_rebuilt.aprx files. The credit and colour profile steps run once. Tone adjusts opacity using local mask coverage without changing parcel geometry. The PNG exports are the visual reference. PDF metadata, font subset IDs and binary hashes can vary across installations. The archive includes all display inputs and the 4,983 selected square-tier measurements for validation. The two fields width and height in inputs/details.csv describe earlier extraction windows. The final scale bars and frame spans come from plates.py.

## 3. Reproduce the national analysis

The raw export is intentionally excluded. Obtain the original archive identified in [the source register](sources.md) through LINZ. The current live layer may be different. Exact snapshot reproduction requires the archived GeoPackage, not just a matching record count. The frozen runner checks its SHA-256. If the original snapshot is unavailable, sections 1 and 2 still work. Never silently substitute a later snapshot for this release.

From the repository root use a new sibling workspace, keeping scripts separate from output. Place 50823.zip and coast.zip in data/raw. If you already have the matching extracted GeoPackage, save it as data/raw/parcels.gpkg and omit extract.py. The archive must have contiguous FIDs 1–2471398. The published metadata extract contains the feature count used by the runner.

    $src = (Get-Location).Path
    $work = New-Item -ItemType Directory ../square-analysis -ErrorAction Stop
    Set-Location $work.FullName
    New-Item -ItemType Directory data/raw,data/processed,analysis,output,validation,temp,artwork/assets,artwork/temp,artwork/docs,concept/assets | Out-Null
    Copy-Item "$src/docs/50823-454414.json" data/raw/
    $env:PYTHONUTF8 = '1'
    $env:TEMP = (Resolve-Path temp).Path
    $env:TMP = $env:TEMP
    $env:MPLCONFIGDIR = $env:TEMP

After placing the archives, run these stages in order.

    & $py "$src/analysis/extract.py"
    & $py "$src/analysis/national.py" data/raw/parcels.gpkg
    & $py "$src/analysis/verify.py"
    & $py "$src/analysis/boundaries.py"
    & $py "$src/analysis/spatial.py"
    & $py "$src/analysis/repair.py"
    & $py "$src/analysis/summary.py"
    & $py "$src/analysis/merge.py"
    Copy-Item data/processed/*/national.csv output/
    & $py -c "import pandas as pd; a=pd.read_csv('output/squares.csv'); a[a.category=='strict'].to_csv('output/strict.csv',index=False)"

The national runner checkpoints each 25,000-row block in a directory named for the GeoPackage digest. Only resume identical code and inputs. Inspect the first failure before continuing. For the survey of regions, boundaries.py requests Stats NZ layer pages. Use archived GeoJSON pages instead when available and compare [source hashes](source-sha256.txt). Repair reassigns points against corrected administrative polygons. No parcel geometry is repaired. Compare output CSVs with results, allowing floating-point serialization differences. Compare the strict ID set exactly.

## 4. Derive display inputs from the national run

From the analysis workspace run the following after the merge.

    & $py "$src/render/assets.py"
    & $py "$src/render/build.py"
    & $py "$src/render/detail.py"

In a fresh copy of the build workspace from section 2, populate inputs with artwork/temp/fabric.png, artwork/temp/coast.png, artwork/docs/details.csv and output/strict.csv. Copy artwork/assets/strict.gpkg and concept/assets/{marks.gpkg,north.gpkg,city.gpkg,figures.json} into assets. The intermediary concept raster is superseded by tone.py. Place the digest folder under data/processed in the build directory to enable render/validate.py --national. Retain the release evidence folder for comparison. Re-run section 2 from tone.py onwards. No title, owner, credential or web-service key is required for rendering.
