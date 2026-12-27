import sys; sys.path.insert(0,'gen'); from stone import *
def base(d,seed,kind,mag,h=.2,H=3.6):
    """Round base, 45-degree side, broken paving over the machine tomb, and pockets for 4 x 2 mm magnets."""
    R=d/2; F=Field((-R-1,-R-1,0),(R+1,R+1,11),h,seed); r=F.rng; F.add(lambda X,Y,Z:np.maximum(np.maximum(np.hypot(X,Y)-(R-.32*np.clip(Z,0,9)),Z-H+.5),-Z-1),(-R-1,-R-1,-1),(R+1,R+1,H+1))
    G=Field((-R-1,-R-1,0),(R+1,R+1,11),h,seed+500); G.rng=r; t=R*.55 if d<36 else 11.; ground(G,[(-R-9,-R-9),(R+9,-R-9),(R+9,R+9),(-R-9,R+9)],H,r,(t,t*.9)); a=G.a
    X,Y,Z=F.ax[0][:,None,None],F.ax[1][None,:,None],F.ax[2][None,None,:]
    if kind=='tomb':       # paving broken away: black plate with a glowing line under it
        w=noise((len(F.ax[0]),len(F.ax[1])),R/h*.8,r,3)[:,:,None]; th=r.uniform(0,6.28); s=X*np.cos(th)+Y*np.sin(th)+R*.28*w; q=-X*np.sin(th)+Y*np.cos(th); lo=(s>R*.1); g=np.minimum(np.abs(q-R*.12),np.minimum(np.abs(s-R*.5)+99*(q>R*.12),np.abs(np.hypot(s-R*.5,q+R*.38)-R*.13)))-.42; pl=np.where(g<0,Z-H+2.1,Z-H+1.35); a=np.where(lo,np.minimum(pl,99),a)
    a=np.maximum(a,np.hypot(X,Y)-(R-.32*np.clip(Z,0,9))); F.a=np.minimum(F.a if kind!='tomb' else np.maximum(F.a,Z-H+2.1),a).astype(np.float32); F.a=np.maximum(F.a,-Z-1).astype(np.float32)
    for k in range(int(3+d/7)): q=r.uniform(.55,.86)*R; t=r.uniform(0,6.28); s=r.uniform(.9,2.4)*(1 if d<36 else 1.25); (chunk if r.random()<.6 else lambda F,c,s,r:block(F,c,(2.2*s,1.6*s,1.3*s),(r.uniform(0,360),r.uniform(-18,18),0),r))(F,(q*np.cos(t),q*np.sin(t),H-.5+s*.2),s,r)
    F.a=np.maximum(F.a,np.hypot(X,Y)-(R-.32*np.clip(Z,0,9))).astype(np.float32); F.rough(.06,1.5)
    for x,y in mag: pocket(F,x,y,0,False)
    return F
PAIR=lambda q:[(-q,0),(q,0)]; TRI=lambda q:[(q*np.cos(a),q*np.sin(a)) for a in(1.571,3.665,5.76)]
def mk(d,s,k,m,tris): 
    f=lambda h:(base(d,s,k,m),tris); return f
base_32_paving_a=mk(32,201,'pave',[(0,0)],40000); base_32_paving_b=mk(32,202,'pave',[(0,0)],40000); base_32_tomb_a=mk(32,203,'tomb',[(0,0)],40000); base_32_tomb_b=mk(32,204,'tomb',[(0,0)],40000)
base_40_paving=mk(40,205,'pave',PAIR(10),50000); base_40_tomb=mk(40,206,'tomb',PAIR(10),50000); base_60_paving=mk(60,207,'pave',TRI(18),80000); base_60_tomb=mk(60,208,'tomb',TRI(18),80000)
def foot(d,m):
    """A thin magnet foot to glue under a figure that already has its own base."""
    def f(h):
        R=d/2-1.5; F=Field((-R-1,-R-1,0),(R+1,R+1,4),.2,300); F.add(lambda X,Y,Z:np.maximum(np.maximum(np.hypot(X,Y)-R,Z-3.),-Z-1),(-R-1,-R-1,-1),(R+1,R+1,4))
        for x,y in m: pocket(F,x,y,0,False)
        return F,9000
    return f
magnet_foot_32=foot(32,[(0,0)]); magnet_foot_40=foot(40,PAIR(10))
