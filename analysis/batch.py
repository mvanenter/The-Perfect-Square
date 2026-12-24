import shapely as s,numpy as np,pandas as pd
from geometry import measure,limits
def batch(g):
    a=g.geometry.to_numpy()
    part,idx=s.get_parts(a,return_index=True)
    holes=np.bincount(idx,weights=s.get_num_interior_rings(part),minlength=len(a))
    r=pd.DataFrame(dict(valid=s.is_valid(a),parts=s.get_num_geometries(a),holes=holes,area=s.area(a),perimeter=s.length(a),category='excluded'))
    ok=(r.valid & (r.parts==1) & (r.holes==0) & (r.area>0)).to_numpy()
    r.loc[ok,'category']='other'
    ix=np.where(ok)[0]
    xy,j=s.get_coordinates(a[ix],return_index=True)
    count=np.bincount(j)
    start=count.cumsum()-count
    # A nonzero robust turn cannot be redundant. Check uncertain determinants exactly.
    prev= np.arange(len(j))-1
    prev[start]=start+count-2
    u=xy-xy[prev]
    v=np.roll(u,-1,axis=0)
    left=u[:,0]*v[:,1]
    right=u[:,1]*v[:,0]
    certain=abs(left-right)>1e-12*(abs(left)+abs(right))
    certain[start+count-1]=False
    turns=np.bincount(j,weights=certain)
    r.loc[ix,'corners']=turns
    candidates=ix[(turns<=4)|(turns<count-1)]
    sub=pd.DataFrame([measure(x) for x in a[candidates]],index=candidates)
    for k in sub:r.loc[candidates,k]=sub[k]
    return r
