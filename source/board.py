import sys; sys.path.insert(0,'gen'); from sheet import *; import manifold3d as M3, shapely, json
R=lambda a:trimesh.transformations.rotation_matrix(np.radians(a),[0,0,1])
S='#96928a'; K='#454b52'; W='#8a8172'
# piece: x, y (mm on a 600 x 400 board), turn, colour. Where the piece's own origin goes
P={'gate':(300,316,0,K),'ruin_a':(26,30,0,S),'ruin_b':(572,24,0,S),'facade':(356,84,40,S),'shards':(438,330,20,K),'barricade_a':(92,222,-24,S),'barricade_b':(236,178,16,S),'fallen_column':(546,238,-78,S),
   'rubble':(66,320,30,S),'supplies':(536,358,10,S),'crater':(262,70,15,S),'bell':(156,340,-30,'#8b7a4f'),'lamp':(414,234,0,S),'lamp2':(188,262,0,S)}
FLOOR={'floor_a':'ruin_a','floor_b':'ruin_b'}
def at(m,p,dz=0): m=m.copy(); m.apply_transform(R(p[2])); m.apply_translation([p[0],p[1],dz]); return m
def pieces(): return {k:at(L(k.rstrip('2') if k=='lamp2' else k),v) for k,v in P.items()}
def center0(m,x,y): c=m.bounds.mean(0); m.apply_translation([x-c[0],y-c[1],-m.bounds[0][2]]); return m
def veil():
    v=trimesh.load('out/veil.stl'); v.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[1,0,0])); v.apply_translation([0,8.8+2.2,11.7]); return v
def figure(x,y,z=0,base=32,h=36,turn=0,c='#b0573c'):
    """A plain stand-in, only to show size."""
    b=trimesh.creation.cylinder(base/2,3.5,sections=48); b.apply_translation([0,0,1.75]); s=h/36; o=[]
    prof=np.array([(0,3.5),(6.6,3.5),(5.2,12),(5.6,18),(7.4,25),(6.6,28.5),(2.4,30),(2.2,31),(3.6,33),(3.7,35.5),(2.4,38),(0,38.8)])*[s,1]; prof[1:,1]=3.5+(prof[1:,1]-3.5)*s; f=trimesh.creation.revolve(prof,sections=32); o=[(b,'#26282b'),(f,c)]
    for m,_ in o: m.apply_translation([x,y,z])
    return o
def vol(a,b): 
    m=lambda q:M3.Manifold(M3.Mesh(np.asarray(q.vertices,np.float32),np.asarray(q.faces,np.uint32))); return (m(a)^m(b)).volume()
if __name__=='__main__':
    for f,r in FLOOR.items(): print(f,'in',r,'overlap mm3 %.1f'%vol(L(f,60.02),L(r)))
    v=veil(); print('veil overlap %.1f'%vol(v,L('gate')))
    q=pieces(); H={k:shapely.unary_union([shapely.Polygon(t) for t in m.triangles[(m.triangles[:,:,2].min(1)<3)][:,:,:2] if abs((t[1]-t[0])[0]*(t[2]-t[0])[1]-(t[1]-t[0])[1]*(t[2]-t[0])[0])>1e-3]).buffer(.3) for k,m in q.items()}
    ks=list(H)
    for i,a in enumerate(ks):
        b=q[a].bounds
        if b[0][0]<0 or b[0][1]<0 or b[1][0]>600 or b[1][1]>400: print('off board',a,b.round().tolist())
        for c in ks[i+1:]:
            g=H[a].distance(H[c]); 
            if g<22: print(a,c,'gap %.0f'%g)
    print('covered %.0f %%'%(shapely.unary_union(list(H.values())).area/2400))
