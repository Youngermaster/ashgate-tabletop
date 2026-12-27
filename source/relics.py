"""What lies under the city: the Gate, its veil, and shards. Smooth, sharp and black, to stand out from the broken stone."""
import sys; sys.path.insert(0,'gen'); from stone import *
def seg(U,V,pts):
    d=None
    for (a,b),(c,e) in zip(pts[:-1],pts[1:]):
        px,py=U-a,V-b; vx,vy=c-a,e-b; t=np.clip((px*vx+py*vy)/(vx*vx+vy*vy),0,1); q=np.hypot(px-t*vx,py-t*vy); d=q if d is None else np.minimum(d,q)
    return d
def door(U,V,g=0,hw=25,sp=34,sl=.74): # an opening with straight sides that close to a point at 36 degrees from upright
    x=np.abs(U)-hw-g; c=np.hypot(1,sl); return np.maximum(x,np.where(True,((V-sp-g*.35)*sl+np.abs(U)-hw-g)/c,0))
OPEN=dict(hw=25,sp=36,sl=.74); BACK=9.; VEIL=2.2
def circuit(U,V):
    u=np.abs(U); P=[[(33,12),(33,40),(39,46),(39,78),(33,84),(33,97)],[(39,12),(39,34),(46,41),(46,66)],[(46,12),(46,28),(53,35),(53,50)],[(27,62),(27,74),(20,81),(20,104)],[(14,84),(14,98),(8,104),(8,112)]]
    d=None
    for p in P: q=seg(u,V,p); d=q if d is None else np.minimum(d,q)
    dots=None
    for x,y in((46,69.5),(53,53.5),(33,100.5),(20,107)): q=np.hypot(u-x,V-y)-2.1; dots=q if dots is None else np.minimum(dots,q)
    return np.minimum(d-.6,np.maximum(dots,-(dots+1.3)))
def gate(h):
    F=Field((-96,-62,0),(96,40,142),h,61); r=F.rng
    ground(F,[(-88,-30),(-60,-52),(-20,-58),(30,-57),(66,-48),(90,-24),(91,10),(74,31),(30,35),(-30,34),(-72,31),(-91,8)],2.6,r)
    # three steps, cut like the gate itself
    for i,(w,y) in enumerate(((66,-42),(58,-34),(50,-26))):
        F.add(lambda X,Y,Z,w=w,y=y,i=i:np.maximum(np.maximum(np.maximum(np.maximum(np.abs(X)-w,y-Y),Y-16),(np.abs(X)-Y*.55-w-y*-.55-6)*.87+0*X),np.maximum(Z-(5.2+3.2*i),-Z-1))*1.,(-w-2,y-2,-1),(w+2,18,16),0)
    z0=11.6
    def body(X,Y,Z):
        z=Z-z0; hw=64-.20*np.maximum(z,0); crown=np.where(np.abs(X)<13,118+0*X,118+(np.abs(X)-13)*.62); crown=np.minimum(crown,137-0*X)
        d=np.maximum(np.maximum(np.abs(X)-hw,np.abs(Y)-(14.5-.045*np.maximum(z,0))),Z-crown); d=np.maximum(d,(np.abs(X)+np.abs(Y)-(hw+8.5))*.71); return np.maximum(d,-Z-1)
    F.add(body,(-68,-17,-1),(68,17,141),0)
    F.cut(lambda X,Y,Z:np.maximum(door(X,Z-z0,0,**OPEN),z0-Z),(-30,-20,z0-1),(30,20,100),0)
    for i,(g,dp) in enumerate(((3.4,5.4),(7.,3.4),(10.6,1.6))):      # stepped frame, front
        F.cut(lambda X,Y,Z,g=g,dp=dp:np.maximum(np.maximum(door(X,Z-z0,g,**OPEN),Y+15.-dp-.045*np.maximum(Z-z0,0)),z0-Z),(-44,-20,z0-1),(44,0,112),0)
    F.cut(lambda X,Y,Z:np.maximum(np.maximum(door(X,Z-z0,2.2,**OPEN),BACK-VEIL-.5-Y),z0-Z),(-32,0,z0-1),(32,20,100),0)    # rebate at the back for the veil
    slope=lambda Z:14.5-.045*np.maximum(Z-z0,0)
    for s in(-1,1): F.cut(lambda X,Y,Z,s=s:np.maximum(circuit(X,Z-z0),.95-0*X-(slope(Z)-s*Y)-0*X if False else (slope(Z)-.95)-s*Y),(-64,-17 if s<0 else 8,14),(64,-8 if s<0 else 17,132),0)
    # the emblem: a broken ring over the door
    def emb(X,Y,Z):
        u,v=X,Z-108; R=np.hypot(u,v); a=np.arctan2(v,u); ring=np.maximum(R-9.,5.8-R); ring=np.maximum(ring,1.5-np.abs(u*np.sin(.9)-v*np.cos(.9))-99*(u*np.cos(.9)+v*np.sin(.9)<0)); core=np.maximum(np.abs(u)+np.abs(v)-3.4,-99.); return np.maximum(np.minimum(ring,core),np.maximum(-Y-(slope(Z)+1.3)+np.clip((108-Z)*.0,0,1),Y+6))
    F.add(emb,(-11,-18,97),(11,0,119),0)
    # one horn has broken away
    n=np.array([.62,.25,.74]); n/=np.linalg.norm(n); w=noise(F.a.shape,7/h,r,3); F.a=np.maximum(F.a,(lambda X,Y,Z:np.minimum(X*n[0]+Y*n[1]+Z*n[2]-(48*n[0]+118*n[2]),99))(F.ax[0][:,None,None],F.ax[1][None,:,None],F.ax[2][None,None,:]).astype(np.float32)+.9*w)
    keep=F.a.copy()
    # the paving it broke through
    for k in range(30):
        a=r.uniform(0,6.283); e=r.uniform(.98,1.12); x=70*e*np.cos(a); y=(-14+36*e*np.sin(a)); 
        if y<-34 and abs(x)<46: continue
        yaw=np.degrees(np.arctan2(y+10,x)); sz=r.uniform(8,15); block(F,(x,y,3.4+r.uniform(0,2.)),(sz,sz*.8,3.4),(yaw,-r.uniform(14,34),r.uniform(-8,8)),r)
    heap(F,(-70,14),14,9,r,34,4.6,2.); heap(F,(72,8),13,8,r,34,4.6,2.); heap(F,(58,-34),9,4,r,14,3.4,2.); heap(F,(-62,-32),9,4,r,14,3.4,2.)
    stone=(F.a<keep-.01)|(np.broadcast_to(F.ax[2][None,None,:],F.a.shape)<3.6)
    F.rough(.28,5,stone.astype(np.float32)); F.rough(.05,3)
    F.fill_under(); return F,240000
def veil(h):
    """The glowing sheet in the door. Print it flat, in a see-through or bright filament."""
    h=.3; F=Field((-30,-2,0),(30,78,4),h,63)
    def f(X,Y,Z):
        U,V=X,Y; R=np.hypot(U,V-34); a=np.arctan2(V-34,U); sw=.55*np.sin(3*a+R*.42)+.35*np.sin(R*.8-2*a); top=1.5+np.clip(sw,-.6,.6)*np.clip((R-2)/6,0,1); return np.maximum(np.maximum(door(U,V,1.7,**OPEN),-V),Z-top)*.9
    F.add(f,(-29,-1,-1),(29,76,4)); return F,90000
def shards(h):
    F=Field((-36,-26,0),(38,26,66),h,71); r=F.rng; ground(F,[(-30,-14),(-10,-21),(16,-20),(32,-8),(33,10),(14,20),(-14,20),(-31,9)],2.4,r,(12,12))
    for (x,y),s,H,(tx,ty),yaw in(((-8,2),9.5,60,(.10,-.05),20),((11,-4),7,42,(-.18,.06),50),((3,11),5,26,(.12,-.2),5),((22,6),4.2,17,(.3,.1),35)):
        ca,sa=np.cos(np.radians(yaw)),np.sin(np.radians(yaw))
        def f(X,Y,Z):
            u=X-x-tx*Z; v=Y-y-ty*Z; p=u*ca+v*sa; q=-u*sa+v*ca; w=s*(1-.35*Z/H); d=np.maximum(np.maximum(np.abs(p)-w,np.abs(q)-w*.72),(np.abs(p)+np.abs(q))*.74-w*1.02); g=np.minimum(np.abs(np.abs(p)-w*.42),np.abs(((Z+3)%15)-7.5)+99*(np.abs(p)>w*.42))-.55; d=np.where((g<0)&(Z<H*.8)&(Z>8)&(s>4.5),np.maximum(d,-(np.maximum(g,w*.72-.9-np.abs(q)))),d); return np.maximum(np.maximum(d,(Z-H+.9*np.abs(p-w*.4)+.3*q)*.7),-Z-1)
        F.add(f,(x-26,y-26,-1),(x+30,y+26,H+4),0)
    for k in range(13): a=r.uniform(0,6.283); block(F,(3+19*np.cos(a),2+13*np.sin(a),3.2),(8,6.5,3.),(np.degrees(a),-r.uniform(12,30),0),r)
    F.rough(.1,3); F.fill_under(); return F,90000
