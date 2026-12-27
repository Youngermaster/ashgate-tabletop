"""Ashgate sculpting kit: signed distance fields on a voxel grid, for FDM-friendly ruined stone.

Every piece starts as a field (negative inside). Shapes are added only inside their own box, so big pieces stay quick.
Units: millimetres. z = 0 is the print bed."""
import numpy as np
from scipy import ndimage as nd
from skimage.measure import marching_cubes
import fast_simplification as fs, trimesh

def smin(a,b,k): 
    if k<=0: return np.minimum(a,b)
    h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
def smax(a,b,k): return -smin(-a,-b,k)
def noise(shape,step,rng,octaves=3,gain=.5):
    """Smooth random field, about -1..1. `step` is the size of a bump, in voxels."""
    o=np.zeros(shape,np.float32); amp=1; tot=0
    for i in range(octaves):
        s=max(step/2**i,2.0); g=[int(np.ceil(n/s))+4 for n in shape]; r=rng.standard_normal(g).astype(np.float32)
        z=[n/s for n in shape]; c=np.meshgrid(*[np.arange(n,dtype=np.float32)/s+1+rng.random() for n in shape],indexing='ij',sparse=True) if False else None
        off=rng.random(len(shape)); idx=[np.arange(n,dtype=np.float32)/s+1+q for n,q in zip(shape,off)]
        a=r
        for ax,ii in enumerate(idx):      # separable, smoothstep
            f=np.floor(ii).astype(int); t=ii-f; t=t*t*(3-2*t); sh=[1]*a.ndim; sh[ax]=-1; t=t.reshape(sh).astype(np.float32)
            a=np.take(a,f,ax)*(1-t)+np.take(a,f+1,ax)*t
        o+=amp*a; tot+=amp**2; amp*=gain
    return o/np.sqrt(tot)/1.1
class Field:
    def __init__(s,lo,hi,h=.45,seed=1):
        s.h=h; s.lo=np.array(lo,float)-2*h; n=np.ceil((np.array(hi)-s.lo)/h).astype(int)+3; s.n=n; s.a=np.full(n,50.,np.float32); s.rng=np.random.default_rng(seed)
        s.ax=[(s.lo[i]+np.arange(n[i])*h).astype(np.float32) for i in range(3)]
    def box(s,lo,hi):
        i0=np.clip(np.floor((np.array(lo)-s.lo)/s.h).astype(int),0,s.n-1); i1=np.clip(np.ceil((np.array(hi)-s.lo)/s.h).astype(int)+1,1,s.n); sl=tuple(slice(a,max(b,a+1)) for a,b in zip(i0,i1))
        return sl,[s.ax[0][sl[0]][:,None,None],s.ax[1][sl[1]][None,:,None],s.ax[2][sl[2]][None,None,:]]
    def add(s,f,lo,hi,k=0): sl,X=s.box(lo,hi); s.a[sl]=smin(s.a[sl],f(*X).astype(np.float32),k)
    def cut(s,f,lo,hi,k=0): sl,X=s.box(lo,hi); s.a[sl]=smax(s.a[sl],-f(*X).astype(np.float32),k)
    def rough(s,amp=.25,step=6,mask=None):
        """Weathering: chips and pits, on the surface only."""
        n=noise(s.a.shape,step/s.h,s.rng,3,.55); b=np.abs(s.a)<4
        s.a[b]+=(amp*n[b]).astype(np.float32) if mask is None else (amp*n[b]*mask[b]).astype(np.float32)
    def fill_under(s,zmax=6.):
        """Lifted slabs and crates get stone under them, so nothing low down needs supports."""
        for k in range(int((zmax-s.lo[2])/s.h),0,-1): s.a[:,:,k-1]=np.minimum(s.a[:,:,k-1],s.a[:,:,k]+.05)
    def mesh(s,tris=160000,bed=0.):
        a=s.a.copy(); z=s.ax[2][None,None,:]; a=np.maximum(a,bed-z)
        lab,k=nd.label(a<0)                     # one solid: drop anything loose
        if k>1: c=np.bincount(lab.ravel()); c[0]=0; keep=c.argmax(); a=np.where((lab==keep)|(lab==0),a,.2)
        lab,k=nd.label(a>=0); 
        if k>1: c=np.bincount(lab.ravel()); c[0]=0; keep=c.argmax(); a=np.where((lab==keep)|(lab==0),a,-.2)   # fill closed voids
        a=np.where(np.abs(a)<2e-3,np.where(a<0,-2e-3,2e-3),a).astype(np.float32); a=np.pad(a,1,constant_values=5.); v,f,_,_=marching_cubes(a,0.,spacing=(s.h,)*3,gradient_direction='ascent'); v=v+s.lo-s.h
        import manifold3d as M3           # simplify inside the manifold library, so the result stays watertight
        M=M3.Manifold(M3.Mesh(v.astype(np.float32),f.astype(np.uint32)))
        if M.status()!=M3.Error.NoError: M=M3.Manifold(M3.Mesh(v.astype(np.float32),f[:,::-1].astype(np.uint32)))
        assert M.status()==M3.Error.NoError,M.status()
        tol=.035
        for _ in range(7):
            q=M.simplify(tol)
            if q.num_tri()<=tris*1.12: break
            tol*=1.35
        g=q.to_mesh(); m=trimesh.Trimesh(np.asarray(g.vert_properties)[:,:3],np.asarray(g.tri_verts),process=False); s.tol=tol
        if m.volume<0: m.invert()
        if m.body_count>1: m=max(m.split(only_watertight=False),key=lambda q:abs(q.volume))
        return m
# ---- 2D helpers (u along a wall, v up) ------------------------------------------------------------
def sd_rect(u,v,u0,v0,u1,v1):
    x=np.abs(u-(u0+u1)/2)-(u1-u0)/2; y=np.abs(v-(v0+v1)/2)-(v1-v0)/2; return np.hypot(np.maximum(x,0),np.maximum(y,0))+np.minimum(np.maximum(x,y),0)
def sd_arch(u,v,c,w,v0,spring,sharp=1.25):
    """Pointed gothic arch opening: centre c, width w, sill v0, springing height; radius = sharp*w (>=1 stays printable)."""
    R=sharp*w; x=np.abs(u-c); d=np.hypot(x+R-w/2,v-spring)-R; r=np.maximum(x-w/2,v0-v); return np.where(v>spring,np.maximum(d,v0-v),r)
def arch_top(w,spring,sharp=1.25): R=sharp*w; return spring+np.sqrt(R*R-(R-w/2)**2)
def masonry(L,H,rng,row=(6.5,9.5),blk=(10,20),h=.45):
    """Random ashlar. Returns arrays on a grid: block id, distance to the nearest joint, and the list of blocks."""
    u=np.arange(0,L+h,h); v=np.arange(0,H+h,h); ids=np.zeros((len(u),len(v)),int); dj=np.zeros((len(u),len(v)),np.float32); B=[]
    y=0
    while y<H+1:
        rh=rng.uniform(*row); x=-rng.uniform(0,blk[1]); jv=(v>=y)&(v<y+rh)
        while x<L+1:
            bw=rng.uniform(*blk); bw=L+1.5-x if L-(x+bw)<7 else bw; bw=bw if x>=0 or x+bw>=7 else 7-x; iu=(u>=x)&(u<x+bw)
            if iu.any() and jv.any():
                U,V=np.meshgrid(u[iu],v[jv],indexing='ij'); d=np.minimum(np.minimum(U-x,x+bw-U),np.minimum(V-y,y+rh-V)); ids[np.ix_(iu,jv)]=len(B); dj[np.ix_(iu,jv)]=d; B.append((max(x,0),y,min(x+bw,L),y+rh,rng.normal(0,1),rng.random()))
            x+=bw
        y+=rh
    return u,v,ids,dj,B
# ---- building blocks --------------------------------------------------------------------------------
def wall(F,o,ang,L,H,t,top,openings=(),seed=0,ledge=None,courses=(),buttress=(),plinth=True,inner=1,tracery=True):
    """A broken ashlar wall. o = start of its outer face, ang = direction in degrees (inside is to the left).
    top(u) = height where the masonry is broken off. openings: dict(c,w,v0,spring,kind). ledge = height of an inside ledge."""
    h=F.h; rng=np.random.default_rng(seed); u,v,ids,dj,B=masonry(L,H,rng,h=h); U,V=np.meshgrid(u,v,indexing='ij')
    # which blocks are still there: under the break line, and resting on something
    keep=np.zeros(len(B),bool); X0=np.array([b[0] for b in B]); X1=np.array([b[2] for b in B]); OV=1.4
    for i in np.argsort([b[1] for b in B],kind='stable'):
        x0,y0,x1,y1,n,r=B[i]
        if (y0+y1)/2>top((x0+x1)/2)+n*2.2: continue
        if y0<1: keep[i]=True; continue
        below=[j for j in range(len(B)) if keep[j] and abs(B[j][3]-y0)<.01 and X1[j]>x0 and X0[j]<x1]
        if not below: continue
        a0=max(x0,min(X0[j] for j in below)-OV); a1=min(x1,max(X1[j] for j in below)+OV)
        if a1-a0<5.5 and a1-a0<x1-x0-.1: continue
        X0[i],X1[i]=a0,a1; keep[i]=True
    m=keep[ids]&(U>=X0[ids])&(U<=X1[ids])&(U<=L)&(V<=H)
    D=np.where(m,-nd.distance_transform_edt(m)*h+h/2,nd.distance_transform_edt(~m)*h-h/2)
    off=np.array([b[4]*.55-.28 for b in B])[ids]; g=np.clip(1-dj/.75,0,1); T=t/2+off-.95*g**1.5; rnd=np.clip(1-dj/2.2,0,1)**2*.35; T-=rnd
    To=T.copy(); Ti=T.copy()
    if plinth: e=np.clip(11-V,0,2.2); To=np.maximum(To,t/2+e-.7*g); Ti=np.maximum(Ti,t/2+np.clip(8-V,0,1.2)-.7*g)
    for y in courses: c=np.where((V>=y-1.8)&(V<=y+3.2),np.clip(V-(y-1.8),0,2.0),0); c=np.where(V>y+1.6,np.clip(y+3.2-V,0,1.6)*1.2,c); To=np.where(c>0,np.maximum(To,t/2+c),To)
    if ledge is not None:
        dep=10.8; c=np.where((V<=ledge)&(V>ledge-dep-3),np.clip(V-(ledge-dep-3),0,dep),0); Ti=np.where(c>0,np.maximum(Ti,t/2+c-.4*np.clip(1-np.abs((U%14)-7)/.8,0,1)),Ti)
    for (c,w,dp,ht) in buttress:                    # stepped, with sloping shoulders
        q=np.zeros_like(V)
        for k,(f,s) in enumerate(((1.,.52),(.62,.82),(.3,1.))): q=np.maximum(q,np.minimum(dp*f,np.clip((ht*s-V)*.6,0,99)))
        b=(np.abs(U-c)<w/2); e=np.clip((w/2-np.abs(U-c))/.8,0,1); j=np.clip(1-np.abs(((V+3.1)%8.3)-4.1)/.7,0,1)*.8
        To=np.where(b&(q>0),np.maximum(To,t/2+q*np.clip(.55+e*.45,0,1)-j),To)
    for op in openings:
        w=op['w']; d=sd_arch(U,V,op['c'],w,op['v0'],op['spring'],op.get('sharp',1.2)); fr=op.get('frame',4.2)
        a=np.arctan2(V-op['spring'],U-op['c']); vo=np.where(V>op['spring'],np.abs(((a*w*.62)%6.5)-3.2),np.abs((V%7.5)-3.7)); jj=np.clip(1-vo/.6,0,1)*.8
        band=(d>0)&(d<fr); pr=np.clip(1.5-np.abs(d-fr*.5)*.25,0,1.6); To=np.where(band,np.maximum(To,t/2+pr-jj),To); Ti=np.where(band,np.maximum(Ti,t/2+pr*.6-jj),Ti)
        splay=(d<=0)&(d>-1.6)
        hole=d+1.2 if False else d
        if op.get('tracery') and tracery:          # mullion, two lancets and a ring: bars 2.6 mm thick, set back
            c0=op['c']; sp=op['spring']; bw=1.5; top_=arch_top(w,sp,op.get('sharp',1.2)); r=w*.2; cy=sp+(top_-sp)*.46
            l=np.minimum(sd_arch(U,V,c0-w/4,w/2-bw,op['v0'],sp-w*.18,1.2),sd_arch(U,V,c0+w/4,w/2-bw,op['v0'],sp-w*.18,1.2)); ring=np.hypot(U-c0,V-cy)-r
            open2=np.minimum(l,ring); tr=np.maximum(d,-open2)          # stone between the openings
            brk=V>op.get('broken',1e9)+3*np.sin(U*.7)
            tr=np.where(brk,5.,tr); solid=(tr<0); D=np.maximum(D,-np.minimum(np.where(solid,5,d),1e3)) if False else D
            D=np.where(d<0,np.maximum(D,np.where(brk,-d,-np.maximum(d,open2))),np.maximum(D,-d)); To=np.where(d<0,2.0,To); Ti=np.where(d<0,2.0,Ti)
        else: D=np.maximum(D,-hole)
    ca,sa=np.cos(np.radians(ang)),np.sin(np.radians(ang))
    def f(X,Y,Z):
        a=(X-o[0])*ca+(Y-o[1])*sa; b=(-(X-o[0])*sa+(Y-o[1])*ca)*inner-t/2; iu=np.clip(a/h,0,len(u)-1.01); iv=np.clip(Z/h,0,len(v)-1.01)
        i=iu.astype(int); j=iv.astype(int); fu=(iu-i); fv=(iv-j)
        def s(M): 
            i_=np.broadcast_to(i,(X.shape[0],Y.shape[1],1)); return ((M[i_,j]*(1-fv)+M[i_,j+1]*fv)*(1-fu)+(M[np.minimum(i_+1,len(u)-1),j]*(1-fv)+M[np.minimum(i_+1,len(u)-1),j+1]*fv)*fu)
        d2=np.maximum(np.maximum(s(D),-Z-1),np.maximum(-a,a-L)); tk=np.where(b<0,-b-s(To),b-s(Ti)); return smax(d2,tk,.8)
    x=[o[0],o[0]+L*ca]; y=[o[1],o[1]+L*sa]; m=t+16; F.add(f,(min(x)-m,min(y)-m,-1),(max(x)+m,max(y)+m,H+2),0)
def chunk(F,c,r,rng,flat=1.,k=.4,squash=(1,1,1)):
    """One broken stone: random planes around a centre."""
    N=rng.normal(size=(9,3)); N/=np.linalg.norm(N,axis=1)[:,None]; dst=r*rng.uniform(.62,1.,9)
    def f(X,Y,Z):
        x,y,z=(X-c[0])/squash[0],(Y-c[1])/squash[1],(Z-c[2])/squash[2]; d=None
        for n,q in zip(N,dst): e=x*n[0]+y*n[1]+z*n[2]-q; d=e if d is None else np.maximum(d,e)
        return np.maximum(d,np.sqrt(x*x+y*y+z*z)-r*1.15)*min(squash)
    R=r*1.2*max(squash); F.add(f,(c[0]-R,c[1]-R,max(c[2]-R,-1)),(c[0]+R,c[1]+R,c[2]+R),k)
def block(F,c,size,rot,rng,k=.3,rr=.7):
    """A squared stone, tumbled: rot = (yaw, pitch, roll) in degrees."""
    M=trimesh.transformations.euler_matrix(*np.radians(rot[::-1]),'sxyz')[:3,:3].T; s=np.array(size)/2; chip=[(rng.normal(size=3),rng.uniform(.78,.97)) for _ in range(3)]
    def f(X,Y,Z):
        x,y,z=X-c[0],Y-c[1],Z-c[2]; p=[M[i,0]*x+M[i,1]*y+M[i,2]*z for i in range(3)]; q=[np.abs(p[i])-s[i]+rr for i in range(3)]
        d=np.sqrt(sum(np.maximum(e,0)**2 for e in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-rr
        for n,g in chip: n=n/np.linalg.norm(n); d=np.maximum(d,p[0]*n[0]+p[1]*n[1]+p[2]*n[2]-g*np.abs(n*s).sum())
        return d
    R=np.linalg.norm(s)+1; F.add(f,(c[0]-R,c[1]-R,max(c[2]-R,-1)),(c[0]+R,c[1]+R,c[2]+R),k)
def heap(F,c,r,ht,rng,n=60,big=4.5,base=0.,ell=(1,1)):
    """A rubble heap: a low mound with stones pressed into it, so nothing hangs in the air."""
    N=noise((64,64),14,rng,3); 
    def g(X,Y): x=(X-c[0])/ell[0]; y=(Y-c[1])/ell[1]; q=np.sqrt(x*x+y*y)/r; i=np.clip(((x/r+1.3)/2.6*63),0,63).astype(int); j=np.clip(((y/r+1.3)/2.6*63),0,63).astype(int); return ht*np.clip(1-q**1.6+.18*N[np.broadcast_to(i,np.broadcast(x,y).shape),np.broadcast_to(j,np.broadcast(x,y).shape)]*(q<1.15),0,2)
    F.add(lambda X,Y,Z:np.where(((X-c[0])/ell[0])**2+((Y-c[1])/ell[1])**2>(r*1.12)**2,9.,(Z-base-g(X,Y)+.6)*.7),(c[0]-r*1.3*ell[0],c[1]-r*1.3*ell[1],-1),(c[0]+r*1.3*ell[0],c[1]+r*1.3*ell[1],ht*1.6+base+2),1.)
    for _ in range(n):
        a=rng.uniform(0,6.283); q=np.sqrt(rng.random())*.98; x=c[0]+r*q*np.cos(a)*ell[0]; y=c[1]+r*q*np.sin(a)*ell[1]; z=base+float(g(np.array([[x]]),np.array([[y]]))[0,0]); s=big*rng.uniform(.4,1)*(1-.35*q)
        if rng.random()<.4: block(F,(x,y,z+s*.12),(s*2,s*1.35,s*1.1),(rng.uniform(0,360),rng.uniform(-28,28),rng.uniform(-28,28)),rng)
        else: chunk(F,(x,y,z+s*.1),s,rng)
def ground(F,poly,th,rng,tile=(15,15),paving=True,bev=1.):
    """The paved footprint: an uneven outline with a sloping edge, and worn flagstones."""
    import shapely, shapely.geometry as sg
    P=sg.Polygon(poly).buffer(-3).buffer(3); x0,y0,x1,y1=P.bounds; h=F.h; xs=np.arange(x0-4,x1+4,h); ys=np.arange(y0-4,y1+4,h); X_,Y_=np.meshgrid(xs,ys,indexing='ij'); ins=shapely.contains_xy(P,X_,Y_)
    d=np.where(ins,-nd.distance_transform_edt(ins),nd.distance_transform_edt(~ins))*h+1.1*noise(ins.shape,9/h,rng,3)
    hh=np.zeros_like(d)
    if paving:                       # irregular flagstones: warped grid with random heights
        wx=X_+1.3*noise(ins.shape,30/h,rng,2); wy=Y_+1.3*noise(ins.shape,30/h,rng,2); r=np.floor(wy/tile[1]).astype(int); sh=(r%2)*tile[0]*.5; c=np.floor((wx+sh)/tile[0]).astype(int); fx=(wx+sh)%tile[0]; fy=wy%tile[1]
        dj=np.minimum(np.minimum(fx,tile[0]-fx),np.minimum(fy,tile[1]-fy)); rt=rng.random((400,400)); hv=rt[(r+200)%400,(c+200)%400]; hh=(hv-.5)*.9-1.0*np.clip(1-dj/.9,0,1)**1.3; lost=rt[(r+77)%400,(c+31)%400]<.12; hh=np.where(lost,-.9+.35*noise(ins.shape,3/h,rng,2),hh)
        crack=np.abs(noise(ins.shape,26/h,rng,2)); hh-=.8*np.clip(1-crack/.035,0,1)
    else: hh=.6*noise(ins.shape,10/h,rng,3)
    def f(X,Y,Z):
        i=np.clip(((X-xs[0])/h).round().astype(int),0,len(xs)-1); j=np.clip(((Y-ys[0])/h).round().astype(int),0,len(ys)-1); i,j=np.broadcast_arrays(i,j); D=d[i,j]; H=hh[i,j]; return np.maximum(np.maximum(Z-th-H,D+np.maximum(Z,0)*bev),-Z-1)*.8
    F.add(f,(x0-5,y0-5,-1),(x1+5,y1+5,th+2),0)

MAG_D,MAG_H=5.3,3.1         # pocket for a 5 x 2.8 mm disc magnet
ROOF=.9                      # solid plastic kept over a pocket that opens downwards
def pocket(F,x,y,z,down=True,d=MAG_D,hh=MAG_H):
    """A round pocket. down=True: opened from above at height z. Otherwise opened from below at height z."""
    lo,hi=(z-hh,z+3) if down else (z-3,z+hh); F.cut(lambda X,Y,Z:np.maximum(np.hypot(X-x,Y-y)-d/2,np.maximum(lo-Z,Z-hi)),(x-4,y-4,lo-1),(x+4,y+4,hi+1))
def lid(F,x,y,z=MAG_H+ROOF,r=MAG_D/2+1.3):
    """A low round boss, so that worn paving never breaks through into the pocket under it."""
    F.add(lambda X,Y,Z:np.maximum(np.maximum(np.hypot(X-x,Y-y)-r+.5*np.clip(Z-z+.5,0,1),Z-z),-Z),(x-r-1,y-r-1,-1),(x+r+1,y+r+1,z+1))
PEG_D,PEG_H=4.,2.2           # printed peg on a ledge, and the hole for it in the floor above
def peg(F,x,y,z): F.add(lambda X,Y,Z:np.maximum(np.maximum(np.hypot(X-x,Y-y)-PEG_D/2+np.clip(Z-z-PEG_H+.6,0,1),Z-z-PEG_H),z-1.5-Z),(x-4,y-4,z-2),(x+4,y+4,z+4))
def flat_above(F,lo,hi,z,up=6):
    F.cut(lambda X,Y,Z:np.maximum(np.maximum(np.maximum(lo[0]-X,X-hi[0]),np.maximum(lo[1]-Y,Y-hi[1])),np.maximum(z-Z,Z-z-up)),(lo[0]-1,lo[1]-1,z-1),(hi[0]+1,hi[1]+1,z+up+1))
def column(F,x,y,z0,z1,r=4.6,broken=False,cap=True,rng=None):
    """A clustered gothic column: a round shaft with four small ones, a base, and a capital that flares at 45 degrees."""
    def f(X,Y,Z):
        a=np.hypot(X-x,Y-y); q=a-r
        for i in range(4): t=i*np.pi/2+np.pi/4; q=np.minimum(q,np.hypot(X-x-(r-.2)*np.cos(t),Y-y-(r-.2)*np.sin(t))-r*.42)
        q=q+.5*np.clip(1-np.abs(((Z-z0+2)%13)-6.5)/.6,0,1); o=np.maximum(np.maximum(np.abs(X-x),np.abs(Y-y)),(np.abs(X-x)+np.abs(Y-y))*.74)
        q=np.minimum(q,o-(r+3.4-np.clip(Z-z0-3.5,0,3.4))) if True else q; q=np.where(Z>z0+7,np.minimum(a-r,q),q)
        if cap: q=np.minimum(q,o-np.clip(r-1+(Z-(z1-9.5)),0,r+3.6)-np.where(Z>z1-9.5,0,-99))
        return np.maximum(np.maximum(q,Z-z1),z0-1-Z)
    R=r+6; F.add(f,(x-R,y-R,z0-2),(x+R,y+R,z1+1),.3)
def crate(F,c,s,yaw,rng):
    ca,sa=np.cos(np.radians(yaw)),np.sin(np.radians(yaw)); hs=np.array(s)/2
    def f(X,Y,Z):
        x=(X-c[0])*ca+(Y-c[1])*sa; y=-(X-c[0])*sa+(Y-c[1])*ca; z=Z-c[2]-hs[2]; q=np.maximum(np.maximum(np.abs(x)-hs[0],np.abs(y)-hs[1]),np.abs(z)-hs[2]); fr=1.9
        e=np.stack(np.broadcast_arrays(hs[0]-np.abs(x),hs[1]-np.abs(y),hs[2]-np.abs(z))); e.sort(0); inner=(e[1]>fr); diag=np.abs(np.abs(x)+np.abs(y)-0)*0
        pl=np.clip(1-np.abs((z%3.4)-1.7)/.45,0,1)*.45; return q+np.where(inner,.95+pl,0)
    R=np.linalg.norm(hs)+1; F.add(f,(c[0]-R,c[1]-R,c[2]-1),(c[0]+R,c[1]+R,c[2]+s[2]+1),.2)
def barrel(F,c,r,H,rng,lying=None):
    def f(X,Y,Z):
        if lying is None: a=np.hypot(X-c[0],Y-c[1]); z=Z-c[2]-H/2; t=np.arctan2(Y-c[1],X-c[0])
        else:
            ca,sa=np.cos(np.radians(lying)),np.sin(np.radians(lying)); z=(X-c[0])*ca+(Y-c[1])*sa; y=-(X-c[0])*sa+(Y-c[1])*ca; w=Z-c[2]-r+.8; a=np.hypot(y,w); t=np.arctan2(w,y)
        R=r*(1-.17*(2*z/H)**2); q=a-R+.4*np.clip(1-np.abs(((t*r)%3.1)-1.55)/.4,0,1); band=(np.abs(np.abs(z)-H*.28)<1.)|(np.abs(np.abs(z)-H*.45)<.9); q=np.where(band,a-R-.45,q); q=np.maximum(q,np.abs(z)-H/2); return np.where((a<R-1.4)&(np.abs(z)>H/2-.9),np.maximum(q,.9-(H/2-np.abs(z))),q)
    K=max(r*1.2,H/2+1) if lying is not None else r*1.2; F.add(f,(c[0]-K,c[1]-K,c[2]-1),(c[0]+K,c[1]+K,c[2]+max(H,2*r)+2),.2)
def plank(F,a,b,w,t,rng,k=.1):
    a=np.array(a,float); b=np.array(b,float); L=np.linalg.norm(b-a); M=(b-a)/L; s=np.cross([0,0,1],M); s/=np.linalg.norm(s); n=np.cross(M,s); c=(a+b)/2; ph=rng.random()*9
    def f(X,Y,Z):
        x,y,z=X-c[0],Y-c[1],Z-c[2]; u=x*M[0]+y*M[1]+z*M[2]; v=x*s[0]+y*s[1]+z*s[2]; q=x*n[0]+y*n[1]+z*n[2]; g=.35*np.clip(1-np.abs((v+.5*np.sin(u*.13+ph))%1.9-.95)/.35,0,1); e=1.6*np.abs(((v+ph)%2.3)-1.15); return np.maximum(np.maximum(np.abs(u)-L/2+e,np.abs(v)-w/2),np.abs(q)-t/2+g)
    R=L/2+w; F.add(f,np.minimum(a,b)-w-1,np.maximum(a,b)+w+1,k)

def overhang(m,limit=38):
    """Down-facing area that a filament printer can't hold: flatter than `limit` degrees from level, away from the bed. mm2 per patch."""
    n=m.face_normals; z=m.triangles_center[:,2]; bad=(n[:,2]<-np.cos(np.radians(limit)))&(z>.5); idx=np.where(bad)[0]
    if not len(idx): return 0.,[]
    adj=m.face_adjacency; k=bad[adj].all(1); import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    G=sp.coo_matrix((np.ones(k.sum()),(adj[k,0],adj[k,1])),shape=(len(n),)*2); _,l=cc(G,directed=False); A=m.area_faces; out=[]
    for q in np.unique(l[idx]):
        f=idx[l[idx]==q]; ar=A[f].sum()
        if ar>7: p=m.triangles[f].reshape(-1,3); e=np.sort((p.max(0)-p.min(0))[:2]); out.append((round(float(ar)),round(float(e[0]),1),m.triangles_center[f].mean(0).round().astype(int).tolist()))
    return float(A[idx].sum()),sorted(out,reverse=True)
