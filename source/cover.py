import sys; sys.path.insert(0,'gen'); from stone import *
from ruins import pier
def oval(a,b,r,n=11,j=.12): return [(a*np.cos(t)*(1+r.uniform(-j,j)),b*np.sin(t)*(1+r.uniform(-j,j))) for t in np.linspace(0,2*np.pi,n,endpoint=False)]
def barricade(h,seed=81,L=88):
    """A knee-high stub of wall, patched with planks and crates."""
    F=Field((-52,-20,0),(52,20,40),h,seed); r=F.rng; ground(F,oval(48,16,r),2.4,r,(13,13)); p=r.uniform(0,6)
    wall(F,(-L/2,-3.5),0,L,36,7.,lambda u:24+8*np.sin(u*.075+p)+(4 if u<20 else 0),[],seed=seed+1)
    heap(F,(26,9),9,5,r,20,3.8,1.8,(1.2,.75)); heap(F,(-30,-10),8,4,r,16,3.4,1.8,(1.3,.6)); return F
def barricade_a(h):
    F=barricade(h); r=F.rng; plank(F,(-34,9.5,2),(-20,4.6,27),7,1.9,r); plank(F,(-26,10.5,2),(-15,4.8,25),6,1.9,r); plank(F,(-17,9.6,2),(-9,4.7,22),6.5,1.9,r); crate(F,(4,9.4,2),(12,12,11),12,r); F.rough(.2,4); F.fill_under(); return F,110000
def barricade_b(h):
    F=barricade(h,91); r=F.rng; barrel(F,(-2,9.5,2),5.6,15,r); barrel(F,(-14.5,10,2),5.4,14,r); plank(F,(10,-10.5,2),(17,-4.4,24),7,1.9,r); plank(F,(19,-10.,2),(24,-4.4,21),6,1.9,r); F.rough(.2,4); F.fill_under(); return F,110000
def fallen_column(h):
    F=Field((-52,-24,0),(56,26,48),h,101); r=F.rng; ground(F,oval(50,20,r),2.4,r,(13,13)); column(F,-33,2,1.8,44,6.4,cap=False)
    F.a=np.maximum(F.a,((F.ax[2][None,None,:]-34-.5*(F.ax[0][:,None,None]+33)+.35*F.ax[1][None,:,None])*.8*(np.abs(F.ax[0][:,None,None]+33)<13)-99*(np.abs(F.ax[0][:,None,None]+33)>=13)).astype(np.float32)+0) 
    x=-14
    for L,yaw,dy in((17,6,1),(14,-9,3),(11,24,-1),(12,-38,-2)):       # drums, half sunk so that they print
        c=(x+L/2,dy); ca,sa=np.cos(np.radians(yaw)),np.sin(np.radians(yaw))
        def f(X,Y,Z):
            p=(X-c[0])*ca+(Y-c[1])*sa; q=-(X-c[0])*sa+(Y-c[1])*ca; z=Z-5.6; a=np.hypot(q,z); d=a-6.4
            for i in range(4): t=i*np.pi/2+.5; d=np.minimum(d,np.hypot(q-6.1*np.cos(t),z-6.1*np.sin(t))-2.7)
            return np.maximum(np.maximum(d,np.abs(p)-L/2+.25*np.abs(q*.6)),-Z-1)
        F.add(f,(c[0]-16,c[1]-16,-1),(c[0]+16,c[1]+16,17),.2); x+=L+3.5
    heap(F,(40,3),9,5,r,20,3.8,1.8); heap(F,(-33,-11),7,3,r,12,3,1.8,(1.4,.6)); heap(F,(6,-10),6,2.5,r,10,2.8,1.8,(1.6,.6)); F.rough(.22,4); F.fill_under(); return F,120000
def rubble(h):
    F=Field((-40,-32,0),(40,32,34),h,111); r=F.rng; ground(F,oval(36,27,r),2.2,r,(13,13)); heap(F,(0,0),25,19,r,120,6.2,1.6,(1.15,.85))
    for c,s,a in(((-9,6,15),(19,9,8),(30,22,8)),((13,-7,10),(16,9,8),(-35,-18,12)),((20,10,5),(13,8,7),(70,10,-10))): block(F,c,s,a,r)
    plank(F,(-26,-14,3),(2,-3,19.5),5,2.,r); F.rough(.25,4); F.fill_under(); return F,110000
def supplies(h):
    h=.32
    F=Field((-30,-26,0),(32,26,34),h,121); r=F.rng; ground(F,oval(27,21,r),2.2,r,(12,12)); crate(F,(-9,3,1.8),(15,15,14),14,r); crate(F,(-9,3,14.6),(11,11,10),40,r); crate(F,(9,-6,1.8),(12,12,11),-20,r); barrel(F,(10,8.5,1.8),6,16.5,r); barrel(F,(-9,-12,1.8),5,13,r); F.rough(.12,4); F.fill_under(17); return F,90000
def crater(h):
    F=Field((-46,-42,0),(46,42,20),h,131); r=F.rng; N=noise((96,96),16,r,3); 
    def f(X,Y,Z):
        q=np.sqrt((X/1.08)**2+Y**2); i=np.clip((X+48),0,95).astype(int); j=np.clip((Y+48),0,95).astype(int); i,j=np.broadcast_arrays(i,j); q=q+2.6*N[i,j]; ht=np.where(q<23,1.2+10.5*np.clip(q/23,0,1)**2.4,11.7*np.clip(1-(q-23)/15.5,0,1)**1.25); a=np.arctan2(Y,X); ht=ht*(1+.10*np.sin(9*a+3*N[i,j])); return np.maximum(np.maximum(Z-ht,(q-38)*.7),-Z-1)*.75
    F.add(f,(-46,-42,-1),(46,42,20)); 
    for k in range(26): a=r.uniform(0,6.283); q=r.uniform(20,33); s=r.uniform(4,9); z=11.7*np.clip(1-abs(q-23)/15.5,0,1); block(F,(q*1.05*np.cos(a),q*np.sin(a),z*.82+.4),(s*1.3,s,2.8),(np.degrees(a),r.uniform(-30,8),r.uniform(-10,10)),r)
    F.rough(.3,4); F.fill_under(); return F,110000
def bell(h):
    """The great bell came down with the tower. It lies cracked in the rubble."""
    F=Field((-40,-34,0),(42,34,48),h,141); r=F.rng; ground(F,oval(37,29,r),2.4,r,(13,13)); heap(F,(0,0),25,7,r,60,4.6,1.6,(1.15,.9))
    pr=np.array([(0,24.5),(2,24.6),(4.5,23.),(7,20.8),(12,18.4),(20,16.4),(28,15.4),(33,14.),(36,10.5),(37.5,6),(38,0)]); th=np.radians(27); c,s=np.cos(th),np.sin(th)
    def f(X,Y,Z):     # axis leans; mouth down in the rubble
        x=X+1; z=Z-3.; a=x*c-z*s; b=x*s+z*c; R=np.hypot(a,Y); o=np.interp(b,pr[:,0],pr[:,1]); d=(R-o)*.86
        for q in(8.6,10.6,26,28): d=d-.55*np.clip(1-np.abs(b-q)/.7,0,1)
        t=np.arctan2(Y,a); cr=np.abs((t+2.35)*np.maximum(o,4)-1.4*np.sin(b*.8)-.5*np.sin(b*2.1))-(1.25-.03*b); d=np.where(b<24,np.maximum(d,-np.maximum(cr,(o-3.2)-R)),d)
        crown=np.maximum(np.maximum(np.abs(a)-6.4,np.abs(Y)-2.6),np.abs(b-39.5)-5.); crown=np.maximum(crown,(np.abs(a)+b-47)*.7); d=np.minimum(d,crown); return np.maximum(np.maximum(d,-b-9),-Z-1)
    F.add(f,(-36,-28,-1),(42,28,48),0); heap(F,(20,-17),9,6,r,18,4,1.6); heap(F,(-20,14),9,6,r,18,4,1.6); F.rough(.14,4); F.fill_under(); return F,130000
def lamp(h):
    h=.3
    """A street shrine: a lamp niche on a stepped plinth, still lit."""
    F=Field((-20,-20,0),(20,20,66),h,151); r=F.rng; ground(F,oval(16.5,16.5,r,9,.08),2.2,r,(9,9)); o=lambda X,Y:np.maximum(np.maximum(np.abs(X),np.abs(Y)),(np.abs(X)+np.abs(Y))*.76)
    def f(X,Y,Z):
        d=o(X,Y); w=np.interp(Z,[0,6,6.01,9,11,30,34,36.5,50,50.01,64],[10.5,10.5,9,9,5.2,4.6,7.6,7.8,7.4,8.2,.6]); q=(d-w)*.8; n=np.maximum(sd_arch(np.minimum(np.abs(X),np.abs(Y)),Z,0,6.4,38,42.5,1.1),3.4-np.maximum(np.abs(X),np.abs(Y))); q=np.maximum(q,-n); return np.maximum(q,np.maximum(Z-61,-Z-1))
    F.add(f,(-13,-13,-1),(13,13,65)); F.add(lambda X,Y,Z:(np.hypot(X,Y)-2.6*np.clip((49-Z)/9,0,1)**.7)*.7+99*(Z>49),(-4,-4,36),(4,4,50)); heap(F,(9,-9),5,2.4,r,9,2.6,1.6); F.rough(.07,3); F.fill_under(); return F,80000
