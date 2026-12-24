from pathlib import Path
import pyogrio as io,pandas as pd
out=next(d for d in Path('data/processed').iterdir() if d.is_dir())
p=Path('data/processed/qualifying.gpkg')
assert not p.exists()
for f in sorted(out.glob('*.gpkg')):
    x=io.read_dataframe(f)
    io.write_dataframe(x,p,layer='qualifying',append=p.exists(),promote_to_multi=True)
print(io.read_info(p)['features'])
