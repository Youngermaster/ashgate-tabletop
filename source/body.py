"""Ashgate figure kit: whole miniatures as distance fields, posed so that a filament printer needs no supports.

Figures face -Y. Local z = 0 is the top of the base. Everything a figure carries is one solid, simple shape."""
import sys; sys.path.insert(0,'gen'); from stone import *; from bases import base,ONE,PAIR
TOP=4.35                                   # figures sink a little into the paving
def rot(yaw=0,pitch=0,roll=0):
    a,b,c=np.radians([yaw,pitch,roll]); Z=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); X=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]); Y=np.array([[np.cos(c),0,np.sin(c)],[0,1,0],[-np.sin(c),0,np.cos(c)]]); return Z@X@Y
def V(*q): return np.array(q,float)
class at:
    """with at(F,(x,y,z),yaw,pitch,roll): everything inside is placed in that frame."""
    def __init__(s,F,o=(0,0,0),yaw=0,pitch=0,roll=0,scale=1.): s.F=F; s.R=rot(yaw,pitch,roll); s.o=V(*o); s.k=scale
    def __enter__(s): R,t,k=s.F.M[-1]; s.F.M.append((R@s.R,R@s.o*k+t,k*s.k)); return s.F
    def __exit__(s,*a): s.F.M.pop()
class Fig(Field):
    def __init__(s,d,top,h=.16,seed=1,kind='pave',mag=ONE,wide=0,deep=None,flat=False):
        deep=wide if deep is None else deep
        if flat: Field.__init__(s,(-wide,-deep,0),(wide,deep,top),h,seed); s.M=[(np.eye(3),V(0,0,0),1.)]; return
        B=base(d,seed,kind,mag,h); nx=int(np.ceil(max(wide-d/2,0)/h)); ny=int(np.ceil(max(deep-d/2,0)/h)); lo=B.lo+2*h-V(nx*h,ny*h,0)
        Field.__init__(s,lo,(d/2+1+nx*h,d/2+1+ny*h,top+TOP),h,seed+1); q=[min(B.a.shape[0],s.a.shape[0]-nx),min(B.a.shape[1],s.a.shape[1]-ny),min(B.a.shape[2],s.a.shape[2])]
        s.a[nx:nx+q[0],ny:ny+q[1],:q[2]]=B.a[:q[0],:q[1],:q[2]]; s.M=[(np.eye(3),V(0,0,TOP),1.)]; s.mag=mag
    def put(s,f,c,r,k=0,mode='add',dep=.5):
        R,t,q=s.M[-1]; cw=R@(np.array(c,float)*q)+t; r=r*q+.8; sl,(X,Y,Z)=s.box(cw-r,cw+r); X,Y,Z=X-t[0],Y-t[1],Z-t[2]
        p=[((R[0,i]*X+R[1,i]*Y+R[2,i]*Z)/q).astype(np.float32) for i in range(3)]; d=(f(*p)*q).astype(np.float32); a=s.a[sl]; k=k*q; dep=dep*q
        if mode=='add': a=smin(a,d,k)
        elif mode=='cut': a=smax(a,-d,k)
        elif mode=='eng': a=np.maximum(a,np.minimum(a+dep,-d))      # a groove or panel, dep deep, following the surface
        elif mode=='emb': a=np.minimum(a,np.maximum(a-dep,d))       # a raised band, dep high, following the surface
        s.a[sl]=a
    # ---- solids ----
    def cone(s,a,b,ra,rb,k=.5,**q):
        a,b=V(*a),V(*b); u=b-a; L=u@u
        def f(x,y,z): t=np.clip(((x-a[0])*u[0]+(y-a[1])*u[1]+(z-a[2])*u[2])/L,0,1); return np.sqrt((x-a[0]-t*u[0])**2+(y-a[1]-t*u[1])**2+(z-a[2]-t*u[2])**2)-(ra+(rb-ra)*t)
        s.put(f,(a+b)/2,np.sqrt(L)/2+max(ra,rb)+k,k,**q)
    def chain(s,P,R,k=.4,**q):
        for i in range(len(P)-1): s.cone(P[i],P[i+1],R[i],R[i+1],k if i==0 else .05,**q)
    def cyl(s,a,b,r,k=.1,r2=None,bev=.25,**q):
        a,b=V(*a),V(*b); L=np.linalg.norm(b-a); u=(b-a)/L; r2=r if r2 is None else r2
        def f(x,y,z): p=(x-a[0])*u[0]+(y-a[1])*u[1]+(z-a[2])*u[2]; e=np.sqrt(np.maximum((x-a[0])**2+(y-a[1])**2+(z-a[2])**2-p*p,0)); w=e-(r+(r2-r)*np.clip(p/L,0,1)); v=np.abs(p-L/2)-L/2; return np.maximum(np.maximum(w,v),(w+v+bev)*.707)
        s.put(f,(a+b)/2,np.hypot(L/2,max(r,r2))+k,k,**q)
    def ell(s,c,r,ang=(0,0,0),k=.5,**q):
        R=rot(*ang); m=min(r)
        def f(x,y,z): x,y,z=x-c[0],y-c[1],z-c[2]; p=[(R[0,i]*x+R[1,i]*y+R[2,i]*z)/r[i] for i in range(3)]; n=np.sqrt(p[0]**2+p[1]**2+p[2]**2); g=np.sqrt((p[0]/r[0])**2+(p[1]/r[1])**2+(p[2]/r[2])**2)+1e-6; return np.where(n<.3,-m*(1-n),n*(n-1)/g)
        s.put(f,c,max(r)+k,k,**q)
    def bx(s,c,size,ang=(0,0,0),r=.4,k=.1,tap=(0,0),**q):
        """Rounded box. tap: how much each side in x and y leans in per mm of height."""
        R=rot(*ang); h=V(*size)/2
        def f(x,y,z):
            x,y,z=x-c[0],y-c[1],z-c[2]; p=[R[0,i]*x+R[1,i]*y+R[2,i]*z for i in range(3)]; e=[np.abs(p[0])-h[0]+tap[0]*p[2]+r,np.abs(p[1])-h[1]+tap[1]*p[2]+r,np.abs(p[2])-h[2]+r]
            return np.sqrt(sum(np.maximum(i,0)**2 for i in e))+np.minimum(np.maximum(np.maximum(e[0],e[1]),e[2]),0)-r
        s.put(f,c,np.linalg.norm(h)+h[2]*max(np.abs(tap))+k,k,**q)
    def ring(s,c,R0,r,ang=(0,0,0),k=.1,gap=None,flat=1.,**q):
        """A torus lying in local x-z (it faces -y). gap = (centre angle, half width) in degrees."""
        R=rot(*ang)
        def f(x,y,z):
            x,y,z=x-c[0],y-c[1],z-c[2]; u,v,w=[R[0,i]*x+R[1,i]*y+R[2,i]*z for i in range(3)]; e=np.hypot(u,w); d=np.maximum(np.abs(e-R0),np.abs(v)*flat)-r if flat!=1. else np.hypot(e-R0,v)-r
            if gap: a=np.degrees(np.arctan2(w,u)); da=np.abs((a-gap[0]+180)%360-180); d=np.maximum(d,np.radians(gap[1]-da)*np.maximum(e,.5))
            return d
        s.put(f,c,R0+r+k,k,**q)
    def plate(s,f2,c,t,rad,ang=(0,0,0),k=.1,bow=0.,**q):
        """A flat shape f2(u, v) in local x-z, t thick, facing -y. bow curves it round a vertical axis."""
        R=rot(*ang)
        def f(x,y,z): x,y,z=x-c[0],y-c[1],z-c[2]; u,w,v=[R[0,i]*x+R[1,i]*y+R[2,i]*z for i in range(3)]; w=w-bow*u*u; a=f2(u,v); b=np.abs(w)-t/2; return np.maximum(np.maximum(a,b),(a+b+.25)*.707)
        s.put(f,c,rad+k,k,**q)
    def loft(s,K,k=.3,kind='round',fold=None,cut=None,lin=False,**q):
        """A body through sections (z, cx, cy, rx, ry). kind: round, square or facet. fold = (count, depth, turn, z where it starts)."""
        K=np.array(sorted(K),float); z0,z1=K[0,0],K[-1,0]; from scipy.interpolate import PchipInterpolator as Pc
        G=[(Pc if kind!='facet' and len(K)>2 and not lin else (lambda a,b:(lambda t:np.interp(t,a,b))))(K[:,0],K[:,i]) for i in range(1,5)]
        def f(x,y,z):
            t=np.clip(z,z0,z1); cx,cy,rx,ry=[g(t).astype(np.float32) for g in G]; u,v=(x-cx)/rx,(y-cy)/ry; m=np.minimum(rx,ry)
            if kind=='round': n=np.sqrt(u*u+v*v)
            elif kind=='square': n=(u**4+v**4)**.25
            else: n=np.maximum(np.maximum(np.abs(u),np.abs(v)),(np.abs(u)+np.abs(v))*.74)
            d=(n-1)*m
            if fold: a=np.arctan2(v,u); g=np.clip((fold[3]-z)/max(fold[3]-z0,.1),0,1)**.7; d=d+fold[1]*g*(1-np.abs(np.sin(a*fold[0]/2+fold[2]+.5*np.sin(a*2+1)+z*.03)))*1.6-fold[1]*g*.6
            d=np.maximum(d*.85,np.maximum(z0-z,z-z1))
            return np.maximum(d,cut(x,y,z)) if cut else d
        c=V(K[:,1].mean(),K[:,2].mean(),(z0+z1)/2); w=max(np.abs(K[:,1]-c[0]+0).max()+K[:,3].max(),np.abs(K[:,2]-c[1]).max()+K[:,4].max())+(fold[1] if fold else 0); s.put(f,c,np.hypot((z1-z0)/2,w*1.2)+k,k,**q)
    def prism(s,a,b,r0,r1,k=.05,n=8,flat=1.,**q):
        """A faceted limb from a to b."""
        a,b=V(*a),V(*b); L=np.linalg.norm(b-a); w=(b-a)/L; e=np.cross(w,[0,0,1.] if abs(w[2])<.9 else [0,1.,0]); e/=np.linalg.norm(e); g=np.cross(w,e)
        def f(x,y,z):
            x,y,z=x-a[0],y-a[1],z-a[2]; t=x*w[0]+y*w[1]+z*w[2]; u=np.abs(x*e[0]+y*e[1]+z*e[2]); v=np.abs(x*g[0]+y*g[1]+z*g[2])*flat; d=np.maximum(np.maximum(u,v),(u+v)*(.74 if n==8 else 1.)) if n!=4 else (u+v)*.75
            return np.maximum(d-(r0+(r1-r0)*np.clip(t/L,0,1)),np.abs(t-L/2)-L/2)
        s.put(f,(a+b)/2,np.hypot(L/2,max(r0,r1)*1.3)+k,k,**q)
    def horn(s,P,r0,r1=.35,k=.3,n=9):
        """A tapering curve through the points P."""
        P=np.array(P,float); from scipy.interpolate import CubicSpline as C; t=np.linspace(0,1,len(P)); Q=C(t,P)(np.linspace(0,1,n)) if len(P)>2 else P; R=np.linspace(r0,r1,len(Q))
        for i in range(len(Q)-1): s.cone(Q[i],Q[i+1],R[i],R[i+1],k if i==0 else .05)
    def rivets(s,P,r=.42):
        for p in P: s.ell(p,(r,)*3,k=.05)
    def finish(s,tris=140000):
        """Trim to the bed, reopen the magnet pockets and check that nothing starts in mid-air."""
        if hasattr(s,'mag'):                        # feet and hems reach down into broken paving
            i=int((TOP+.45-s.lo[2])/s.h); j=int((2.4-s.lo[2])/s.h); top=s.a[:,:,i].copy()
            for k in range(j,i): s.a[:,:,k]=np.minimum(s.a[:,:,k],top+.02)
            r=np.hypot(s.ax[0][:,None],s.ax[1][None,:])
            for x,y in s.mag: pocket(s,x,y,0,False)
        return s,tris
def poly(P):
    """Distance to a closed outline, as a flat shape for plate()."""
    P=np.array(P,float); Q=np.roll(P,-1,0)
    def f(u,v):
        d=None; ins=np.zeros(np.broadcast(u,v).shape,bool)
        for (a,b),(c,e) in zip(P,Q):
            vx,vy=c-a,e-b; t=np.clip(((u-a)*vx+(v-b)*vy)/(vx*vx+vy*vy),0,1); q=np.hypot(u-a-t*vx,v-b-t*vy); d=q if d is None else np.minimum(d,q)
            if e!=b: ins^=((v<b)!=(v<e))&(u<a+(v-b)*vx/vy)
        return np.where(ins,-d,d)
    return f
def islands(F,mn=.12):
    """Places where a layer starts with nothing under it. Returns (area mm2, x, y, z) for each."""
    a=F.a<0; a[:,:,F.ax[2]<0]=False; lab,n=nd.label(a);
    if n>1: c=np.bincount(lab.ravel()); c[0]=0; a=lab==c.argmax()
    out=[]; k0=int(np.argmax(a.any((0,1)))); S=np.ones((3,3),bool)
    for k in range(k0+1,a.shape[2]):
        A=a[:,:,k]
        if not A.any(): break
        l,n=nd.label(A,S)
        if n:
            ok=np.unique(l[nd.binary_dilation(a[:,:,k-1],S)]); ct=np.bincount(l.ravel(),minlength=n+1)
            for i in range(1,n+1):
                if i not in ok: # how wide does it get before it joins something?
                    x,y=np.argwhere(l==i).mean(0); out.append((round(ct[i]*F.h**2,2),round(float(F.ax[0][int(x)]),1),round(float(F.ax[1][int(y)]),1),round(float(F.ax[2][k]-TOP),1)))
    return out
