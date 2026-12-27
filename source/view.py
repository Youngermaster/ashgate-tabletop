import pyvista as pv, numpy as np, trimesh, sys, os
pv.OFF_SCREEN=True
def pd(m): return pv.PolyData(np.asarray(m.vertices),np.hstack([np.full((len(m.faces),1),3),m.faces]).ravel())
def shot(items,out,frm=(-35,28),at=None,span=None,size=(1400,1050),bg='#a59f94',floor='#b9b4aa',paint=True):
    """items: (mesh, colour). Paint: dry-brush look, raised edges lighter, recesses darker."""
    p=pv.Plotter(off_screen=True,window_size=size,lighting='none'); p.set_background(bg); L=[]
    from matplotlib.colors import to_rgb
    for m,c,*fl in items:
        two=None
        if isinstance(c,tuple): c,two,cut=c
        d=pd(m).compute_normals(split_vertices=False,feature_angle=40)
        if fl: p.add_mesh(pd(m).compute_normals(split_vertices=True,feature_angle=30),color=c,smooth_shading=False,ambient=.25,diffuse=.75)
        elif paint:
            v=m.vertices; A=trimesh.graph.smooth_shade if False else None
            import scipy.sparse as sp; e=m.edges_unique; n=len(v); G=sp.coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr(); dg=np.maximum(np.asarray(G.sum(1)).ravel(),1); s=v.copy()
            for _ in range(8): s=G@s/dg[:,None]
            cv=((v-s)*m.vertex_normals).sum(1); 
            for _ in range(1): cv=.5*cv+.5*(G@cv)/dg
            k=np.clip(cv/.35,-1,1); base_=np.array(to_rgb(c))[None] if two is None else np.where((m.vertices[:,2]<cut)[:,None],np.array(to_rgb(two))[None],np.array(to_rgb(c))[None]); col=base_*(1+np.where(k>0,.75*k,.62*k))[:,None]; d['c']=(np.clip(col,0,1)*255).astype(np.uint8); p.add_mesh(d,scalars='c',rgb=True,smooth_shading=True,ambient=.18,diffuse=.85,specular=.04)
        else: p.add_mesh(d,color=c,smooth_shading=True,ambient=.18,diffuse=.85)
        L.append(m.bounds)
    lo=np.min([b[0] for b in L],0); hi=np.max([b[1] for b in L],0); at=(lo+hi)/2 if at is None else np.array(at,float); span=span or np.linalg.norm(hi-lo)*1.02
    if floor: p.add_mesh(pv.Plane(center=(at[0],at[1],lo[2]-.05),i_size=span*60,j_size=span*60),color=floor,ambient=.25,diffuse=.75)
    a,e=np.radians(frm); d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]); p.camera.view_angle=24; p.camera.focal_point=at; p.camera.position=at+d*span/2/np.tan(np.radians(12)); p.camera.up=(0,0,1)
    right=np.array([np.cos(a),np.sin(a),0])
    k=pv.Light(position=at+span*(-1.5*right+.9*d*[1,1,0]+np.array([0,0,1.7])),focal_point=at,intensity=.95,color='#fff1dc'); k.positional=False; p.add_light(k)
    f=pv.Light(position=at+span*(1.6*right+d*[1,1,0]+np.array([0,0,.7])),focal_point=at,intensity=.35,color='#d5e2ff'); p.add_light(f); p.add_light(pv.Light(light_type='headlight',intensity=.18))
    p.enable_shadows(); p.enable_ssao(radius=span*.03,bias=.2,kernel_size=96); p.enable_anti_aliasing('ssaa'); p.reset_camera_clipping_range(); p.screenshot(out); p.close()
if __name__=='__main__':
    m=trimesh.load(sys.argv[1]); shot([(m,'#8d8a84')],sys.argv[2],eval(sys.argv[3]) if len(sys.argv)>3 else (-35,28))
