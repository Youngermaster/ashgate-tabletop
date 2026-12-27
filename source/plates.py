import sys,subprocess,re,os,zipfile,json; sys.path.insert(0,'gen'); from sheet import *; import shapely
R=lambda a:trimesh.transformations.rotation_matrix(np.radians(a),[0,0,1])
from scipy import ndimage as nd
from scipy.signal import fftconvolve
PL={'01_corner_ruin_a':['ruin_a','floor_a'],'02_corner_ruin_b':['ruin_b','floor_b','lamp','lamp','shards'],'03_cathedral_front':['facade','barricade_a','barricade_b','supplies'],'04_the_gate':['gate'],'05_veil':['veil'],
 '06_small_cover':['crater','fallen_column','bell','rubble'],'07_bases_32mm_x12':['base_32_paving_a','base_32_tomb_a','base_32_paving_b','base_32_tomb_b']*3,'08_bases_40mm_x6_60mm_x2':['base_60_paving','base_60_tomb']+['base_40_paving','base_40_tomb']*3,'09_magnet_feet_32_x8_40_x8':['magnet_foot_40']*8+['magnet_foot_32']*8,'00_magnet_gauge':['magnet_gauge'],
 '10_the_buried':['doorward','locksmith']+['sleeper_a','sleeper_b']*2,'11_the_oathbound':['bellringer']+['watch_a','watch_b']*2,'12_the_scrapkin':['boss']+['scav_a','scav_b']*2,'13_monsters':['wallwalker','cellar_worm','gargoyle'],'14_pilgrim_engine':['pilgrim_engine'],'15_scrap_hauler':['hauler']}
FIG=tuple('10 11 12 13'.split()); CART=('14','15')
BED=206
def mask(m):
    v=m.triangles[:,:,:2]; x0,y0=m.bounds[0][:2]; w,h=np.ceil(m.bounds[1][:2]-m.bounds[0][:2]).astype(int)+1; q=np.zeros((w+1,h+1),bool); p=np.vstack([m.vertices[:,:2],v.mean(1)]); q[tuple((p-[x0,y0]).astype(int).T)]=1; return nd.binary_fill_holes(nd.binary_closing(np.pad(q,3),iterations=2))[3:-3,3:-3]
def nest(names):
    occ=np.zeros((BED,BED),bool); out=[]
    for n in names:
        best=None; m0=L(n)
        for a in(0,90,180,270,45,135):
            m=m0.copy(); m.apply_transform(R(a)); m.metadata['a']=a; k=mask(m); w,h=k.shape
            if w>BED or h>BED: continue
            big=nd.binary_dilation(np.pad(k,3),iterations=3); o=np.pad(occ,3); hit=fftconvolve(o.astype(float),big[::-1,::-1].astype(float),'valid')>.5; ok=np.argwhere(~hit)
            if len(ok): c=ok[:,0]*0+np.maximum(ok[:,0]+w,ok[:,1]+h)*1.+(ok[:,0]+ok[:,1])*.02; i=c.argmin(); 
            if len(ok) and (best is None or c[i]<best[0]): best=(c[i],a,ok[i],k,m)
        assert best,('does not fit',n,names); _,a,(x,y),k,m=best; occ[x:x+k.shape[0],y:y+k.shape[1]]|=k; m.apply_translation([x-m.bounds[0][0],y-m.bounds[0][1],-m.bounds[0][2]]); out.append((n,m))
    lo=np.min([m.bounds[0] for _,m in out],0); hi=np.max([m.bounds[1] for _,m in out],0)
    for _,m in out: m.apply_translation([110-(lo[0]+hi[0])/2,110-(lo[1]+hi[1])/2,0])
    return out
C={}
def items(k):
    if k not in C: C[k]=nest(PL[k])
    return C[k]
FIGN='sleeper_a sleeper_b doorward locksmith watch_a watch_b bellringer scav_a scav_b boss gargoyle cellar_worm wallwalker'.split()
SET={'0.2':(.08,3,12,8),'0.4':(.2,3,10,4),'0.6':(.3,2,10,3)}      # layer, walls, infill, top/bottom layers
def cfg(k,noz):
    lay,w,inf,tb=SET[noz]
    if k[:2] in FIG or k[1:] in FIGN: return (.08 if noz=='0.2' else .12),3,12,(8 if noz=='0.2' else 6)
    if k[:2] in CART or k[1:] in('pilgrim_engine','hauler'): return (.1 if noz=='0.2' else .16),2,8,6
    if 'base' in k or 'feet' in k: return (.12 if noz=='0.4' else .2),w,(20),5
    if 'veil' in k: return .2 if noz=='0.4' else .24,w,100,4
    return lay,w,inf,tb
def write(path,k,noz):
    lay,w,inf,tb=cfg(k,noz); O=items(k); base=[];ob=[];bu=[];ms=[];rg=[];sp=[]; U={}
    for n,m in O:
        a=np.radians(m.metadata['a']); c,q=np.cos(a),np.sin(a)
        if n not in U:                               # the mesh as sculpted; every copy is a placed instance of it
            g=L(n); U[n]=i=len(U); d=i+2; v=g.vertices; base.append(f'<base name="{n}" displaycolor="#a7a39a"/>'); ob.append(f'<object id="{d}" type="model" name="{n}" pid="1" pindex="{i}"><mesh><vertices>'+''.join('<vertex x="%.3f" y="%.3f" z="%.3f"/>'%tuple(p) for p in v)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in g.faces)+'</triangles></mesh></object>')
            ms.append(f'<object id="{d}"><metadata key="name" value="{n}"/><metadata key="wall_loops" value="{w}"/><metadata key="sparse_infill_density" value="{inf}%"/><part id="{d}" subtype="normal_part"><metadata key="name" value="{n}"/></part></object>')
            rg.append(f'<object id="{i+1}"><range min_z="0" max_z="{int(v[:,2].max())+20}"><option opt_key="extruder">0</option><option opt_key="wall_loops">{w}</option><option opt_key="sparse_infill_density">{inf}%</option><option opt_key="layer_height">{lay}</option></range></object>')
            sp.append(f'<object id="{d}"><metadata type="object" key="name" value="{n}"/><metadata type="object" key="perimeters" value="{w}"/><metadata type="object" key="fill_density" value="{inf}%"/><volume firstid="0" lastid="{len(g.faces)-1}"><metadata type="volume" key="name" value="{n}"/></volume></object>')
        g=L(n); g.apply_transform(R(m.metadata['a'])); t=m.bounds[0]-g.bounds[0]; bu.append(f'<item objectid="{U[n]+2}" transform="{c:.6f} {q:.6f} 0 {-q:.6f} {c:.6f} 0 0 0 1 {t[0]:.3f} {t[1]:.3f} {t[2]:.3f}"/>')
    H='<?xml version="1.0" encoding="UTF-8"?>'; os.makedirs(os.path.dirname(path),exist_ok=True)
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        z.writestr('[Content_Types].xml',H+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="application/xml"/><Default Extension="xml" ContentType="application/xml"/></Types>'); z.writestr('_rels/.rels',H+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="model" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('Metadata/model_settings.config',H+'<config>'+''.join(ms)+'</config>'); z.writestr('Metadata/layer_config_ranges.xml',H+'<objects>'+''.join(rg)+'</objects>'); z.writestr('Metadata/Slic3r_PE_model.config',H+'<config>'+''.join(sp)+'</config>')
        z.writestr('3D/3dmodel.model',H+'<model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><basematerials id="1">'+''.join(base)+'</basematerials>'+''.join(ob)+'</resources><build>'+''.join(bu)+'</build></model>')
def slc(path,k,noz,flow):
    lay,w,inf,tb=cfg(k,noz); o=f'/tmp/s{noz}.gcode'; ini=f'n{noz[-1]}.ini'
    subprocess.run(['prusa-slicer','--load',ini,'--layer-height',str(lay),'--first-layer-height',str(max(lay,.2)),'--perimeters',str(w),'--fill-density',f'{inf}%','--fill-pattern','gyroid' if inf<100 else 'rectilinear','--top-solid-layers',str(tb),'--bottom-solid-layers',str(tb),'--brim-width','0','--filament-max-volumetric-speed',str(flow),'--filament-density','1.24','-g','--dont-arrange','-o',o,path],capture_output=True,text=True); t=open(o).read()[-90000:]
    return re.search(r'normal mode\) = (.*)',t).group(1),round(float(re.search(r'filament used \[g\] = ([\d.]+)',t).group(1)))
if __name__=='__main__':
    noz=sys.argv[1]; T=json.load(open(f'times_{noz}.json')) if os.path.exists(f'times_{noz}.json') else {}; only=sys.argv[2:]
    if noz=='pieces':
        for n in (only or dict.fromkeys(sum(PL.values(),[]))): PL['_'+n]=[n]; C['_'+n]=nest([n]); write(f'pieces/{n}.3mf','_'+n,'0.4' if n in FIGN else '0.6'); del PL['_'+n]
        sys.exit()
    for k in PL:
        if only and k[:2] not in only: continue
        f=f'plates/nozzle_{noz}/{k}.3mf'; write(f,k,noz); print(k,os.path.getsize(f)//1024,'KB',flush=True)
        if os.environ.get('WRITE'): continue
        T[k]=slc(f,k,noz,2.4 if noz=='0.2' else 12); print(noz,k,*T[k],os.path.getsize(f)//1024,'KB',flush=True); json.dump(T,open(f'times_{noz}.json','w'))
