"""The Scrapkin: cellar mushrooms that woke up, put on whatever they found, and came upstairs to loot."""
import sys; sys.path.insert(0,'gen'); from body import *
def cap(F,z,R,H,seed,tilt=(0,0),r0=3.,warts=9,dome=.55,drip=0):
    """The hat. Its underside is a 45-degree cone with gills, so it prints without supports."""
    with at(F,(0,0,z),0,tilt[0],tilt[1]):
        d=(R-r0)*.98; F.loft([(-.8,0,0,r0*.86,r0*.86),(0,0,0,r0,r0),(d,0,0,R,R),(d+R*.13,0,0,R*1.01,R*1.01),(d+H*dome,0,0,R*.8,R*.8),(d+H*.86,0,0,R*.44,R*.44),(d+H,0,0,R*.12,R*.12)],.2,lin=False)
        n=int(R*3.2); F.put(lambda x,y,q:np.maximum((np.abs(((np.arctan2(y,x)*n/2/np.pi)%1)-.5)*np.hypot(x,y)*2*np.pi/n-np.hypot(x,y)*np.pi/n*.55)*-1 if False else np.abs(((np.arctan2(y,x)*n/2/np.pi)%1)-.5)*np.hypot(x,y)*2*np.pi/n-.28,np.maximum(q-d+.3,.2-q)),(0,0,d/2),R*1.1,mode='eng',dep=.45)
        r=np.random.default_rng(seed)
        for i in range(warts):
            a=i*2.4+r.random(); q=r.uniform(.15,.86)*R; zz=np.interp(q/R,[0,.12,.44,.8,1.],[d+H,d+H,d+H*.86,d+H*dome,d+R*.13]); s=r.uniform(.09,.17)*R; F.ell((q*np.cos(a),q*np.sin(a),zz-.1*s),(s,s,s*.55),k=.25)
def eyes(F,z,y,dx=1.35,r=.95,brow=True):
    for s in(-1,1):
        F.ell((s*dx,y+.25,z),(r*1.35,.9,r*1.35),mode='cut',k=.2); F.ell((s*dx,y+.55,z),(r,r,r),k=.05); F.put(lambda a,b,c,s=s:np.hypot(a-s*dx*.9,c-z+.05)-r*.42,(s*dx,y-.4,z),r*1.3,mode='eng',dep=.45)
        if brow: F.cone((s*(dx-1.),y-.1,z+r*1.05),(s*(dx+1.1),y+.35,z+r*1.7),.55,.5,.15)
def mouth(F,z,y,w,h=1.,teeth=3,smile=.12):
    f=lambda a,c:np.maximum(np.abs(c-z-smile*a*a/w*1.6)-h*np.sqrt(np.clip(1-(a/w)**2,0.02,1)),np.abs(a)-w); F.put(lambda a,b,c:np.maximum(f(a,c),b-y-2.4),(0,y,z),w+2,mode='eng',dep=.95)
    for i in range(teeth): a=(i-(teeth-1)/2)*w*1.45/max(teeth-1,1); F.cone((a,y+.55,z-h*1.+smile*a*a/w*1.6),(a*.98,y+.2,z+h*.35+smile*a*a/w*1.6),.5,.22,.05)
def body(F,H=13.5,R=4.4):
    F.loft([(-.5,0,.3,R*.5,R*.5),(1.2,0,.3,R*.62,R*.6),(3,0,.2,R*.92,R*.9),(6.5,0,0,R,R*.98),(H*.75,0,-.2,R*.76,R*.76),(H+.4,0,-.4,R*.7,R*.72)],.4)
    for s in(-1,1): F.bx((s*R*.5,-1.2,1.2),(3.,5.2,2.9),(-s*14,0,0),r=1.,k=.4); F.put(lambda a,b,c,s=s:np.abs(b+2.2)-.25,(s*R*.5,-2.4,1.5),2.6,mode='eng',dep=.35)
    F.put(lambda a,b,c:np.abs(c-4.9+.12*a)-.7,(0,0,5),R*1.5,mode='emb',dep=.45); F.bx((.5,-R*1.02,4.9),(2.,1.1,2.),r=.25)
    F.put(lambda a,b,c:np.maximum(np.abs(np.abs(a-1.4)-1.5)-.22,np.abs(c-7)-1.2) if False else np.maximum(np.maximum(np.abs(a+1.8)-1.2,np.abs(c-7.4)-1.1),b),(-1.8,-R,7.4),2.4,mode='emb',dep=.35)
def limb(F,P,r=1.25,hand=1.55,to=None):
    A,B,C=[V(*p) for p in P]; F.cone(A,B,r,r*.92,.3); F.cone(B,C,r*.92,r*1.12,.1); F.ell(C,(hand,)*3,k=.25)
    if to is not None: F.cone(B,to,r,r*.8,.4)
def scav_a(h):
    """The sack carrier, with a stolen lamp."""
    F=Fig(32,40,h,430,'pave')
    with at(F,(0,-1.6,0),8):
        body(F); cap(F,14.2,7.4,7.2,3,(-10,4)); eyes(F,11.9,-3.2); mouth(F,9.2,-3.5,1.9,.7,3)
        # the sack stands on the ground and leans on its back
        F.loft([(-.3,.6,7.2,4.4,3.7),(4,.7,7.2,5.8,4.7),(9,.6,6.6,5.2,4.2),(13.5,.3,6.,2.6,2.3),(15.2,.3,6.,1.5,1.4),(17.4,.3,6.2,2.4,2.2)],.2,fold=(7,.4,.5,16)); F.put(lambda a,b,c:np.abs(c-15.2)-.45,(.3,6,15.2),3,mode='emb',dep=.45)
        F.put(lambda a,b,c:np.maximum(np.abs(np.maximum(np.abs(a-1.5),np.abs(c-6.5))-1.7)-.22,9-b),(1.5,11,6.5),3.4,mode='emb',dep=.35)
        F.cyl((2.4,6.4,14),(4.2,7.2,22),1.,k=.1); F.cyl((3.9,7.1,20.6),(4.2,7.2,22),1.45)                   # a length of pipe sticks out
        limb(F,[(3.6,-.4,8.8),(5.6,-1.8,5.6),(6.2,-4.6,6.9)],to=(4.,-.6,2.6)); limb(F,[(-3.6,-.2,9.2),(-5.4,1.2,7.6),(-4.4,3.6,10.5)],to=(-3.8,1.,3.5))
        L=(6.3,-5.2); F.loft([(-.6,*L,2.3,2.3),(1,*L,2.3,2.3)],.05,'square',lin=True); F.loft([(.9,*L,1.8,1.8),(4.6,*L,1.8,1.8)],.05,'square'); F.put(lambda a,b,c:np.maximum(np.minimum(np.abs(a-L[0]),np.abs(b-L[1]))-.95,np.abs(c-2.8)-1.4),(*L,2.8),3.4,mode='eng',dep=.7); F.loft([(4.3,*L,2.1,2.1),(4.8,*L,2.2,2.2),(6.8,*L,.7,.7)],.05,'square',lin=True)
    return F.finish(130000)
def scav_b(h):
    """In a cooking pot, behind a barrel lid, with a spanner as tall as itself."""
    F=Fig(32,40,h,431,'pave')
    with at(F,(0,1.,0),-6):
        body(F); eyes(F,11.6,-3.2); mouth(F,8.9,-3.5,1.9,.7,2)
        cap(F,14.,6.2,3.4,5,(-6,-5),warts=0)
        with at(F,(0,0,14),0,-6,-5): 
            F.cyl((0,0,3.2),(0,0,10.2),5.6,r2=6.,bev=.6); F.put(lambda a,b,c:np.abs(c-3.9)-.6,(0,0,4),8,mode='emb',dep=.6); F.put(lambda a,b,c:np.abs(c-9.4)-.45,(0,0,9.4),8,mode='emb',dep=.5); F.rivets([(5.9*np.cos(a),5.9*np.sin(a),6.8) for a in np.arange(0,6.2,.785)],.55); F.ell((1.6,1.,10.2),(2.4,2.,.9),k=.2)
        limb(F,[(3.6,-.4,8.8),(5.8,-2.,6.2),(4.4,-5.4,7.)],to=(4.,-.6,2.6)); limb(F,[(-3.6,-.4,9.),(-6.2,-1.4,7.4),(-7.,-4.4,10.4)],to=(-4.,-.4,2.6))
        with at(F,(4.2,-7.4,4.9),10,-6):                                     # barrel lid
            F.cyl((0,.8,0),(0,-.9,0),5.5,bev=.4); F.put(lambda a,b,c:np.maximum(np.abs(((a+20)%2.4)-1.2)-.2,np.maximum(np.hypot(a,c)-4.4,np.abs(b)-1.6)),(0,-1,0),5.6,mode='eng',dep=.45); F.put(lambda a,b,c:np.maximum(np.abs(np.hypot(a,c)-4.9)-.6,np.abs(b)-1.6),(0,-1,0),6,mode='emb',dep=.4); F.ell((0,-1.1,0),(1.5,.9,1.5),k=.1); F.rivets([(4.9*np.cos(a),-1.3,4.9*np.sin(a)) for a in np.arange(0,6.2,.785)],.42)
        S=(-7.1,-4.8); F.cyl((*S,-.8),(*S,19),1.,k=.1); F.put(lambda a,b,c:np.maximum(np.maximum(np.hypot(a-S[0],c-20.6)-3.,-np.maximum(np.maximum(np.abs(a-S[0]+.55*(c-20.6))-1.15,20.-c),-99)),np.abs(b-S[1])-1.),(*S,20.6),4)
    return F.finish(130000)
def boss(h):
    """The Kettle: a giant toadstool with a stove for a belly. Both knuckles on the ground."""
    F=Fig(40,64,h,432,'pave',ONE,6)
    with at(F,(0,1.5,0),6):
        for s in(-1,1): F.bx((s*6.6,-3.4,2.4),(6.6,10,5.8),(-s*12,0,0),r=1.8,k=.6); F.put(lambda a,b,c,s=s:np.maximum(np.abs(b+5.6)-.4,.5-c),(s*6.6,-6,3),5,mode='eng',dep=.5)
        F.loft([(-.6,0,1,6.4,5.6),(1.5,0,1,7.5,6.5),(6,0,.4,10.4,9.4),(12,0,0,11.2,10.2),(19,0,0,9.2,8.6),(27,0,-.6,7.2,6.8),(33,0,-.8,6.4,6.4)],.6)
        # stove belly
        F.cyl((0,-6,12.2),(0,-11.4,12.2),6.3,bev=.5); F.ring((0,-11.2,12.2),5.2,.85); F.put(lambda a,b,c:np.maximum(np.maximum(np.abs(a)-3.1,np.abs(c-12.2)-2.7),.55-np.abs(((a+10.02)%1.67)-.835)*1.),(0,-11.4,12.2),4.6,mode='eng',dep=1.2); F.cyl((-5.7,-10.4,10.6),(-5.7,-10.4,13.8),.8); F.bx((4.8,-11.6,12.2),(1.4,1.6,3.),r=.4); F.rivets([(6.*np.cos(a),-10.9,12.2+6.*np.sin(a)) for a in np.arange(.4,6.4,.785)],.5)
        for z in(6.6,18.4): F.put(lambda a,b,c,z=z:np.maximum(np.abs(c-z-.03*a)-.9,-b*0-9),(0,0,z),14,mode='emb',dep=.6)
        eyes(F,27.8,-7.2,2.6,1.6); mouth(F,23.4,-8.2,4.4,1.5,5,.05)
        for s in(-1,1): F.horn([(s*4.3,-6.6,22.),(s*5.2,-8.6,23.),(s*5.,-8.9,26.6)],1.05,.35)
        with at(F,(0,-.6,0)): cap(F,32.,13.,13.,11,(-7,3),6.2,13,.6)
        for s in(-1,1):       # arms
            F.cone((s*9,0,21),(s*14.4,-2.6,13),3.6,3.2,.8); F.cone((s*14.4,-2.6,13),(s*13.4,-8.6,4.6),3.3,3.6,.3); F.bx((s*13.2,-9.6,2.9),(7.,6.4,6.6),(s*8,0,0),r=1.9,k=.4)
            for i in range(3): F.put(lambda a,b,c,i=i,s=s:np.maximum(np.abs(a-s*13.2-1.7*(i-1))-.28,np.maximum(b+10.2,.5-c)),(s*13.2,-12,2.9),4,mode='eng',dep=.6)
            F.put(lambda a,b,c:np.abs(c-9.6)-1.1,(s*14.,-5.4,9.6),4.6,mode='emb',dep=.7); F.rivets([(s*14.+4.2*np.cos(t),-5.4+4.2*np.sin(t),9.6) for t in(-1.57,-.6,-2.5)],.5)
            F.cone((s*14.4,-2.6,13),(s*10.,-.6,6),3.1,2.6,.5)
        F.bx((10.4,-.4,21.6),(7.4,8.,5.4),(0,0,28),r=.5,tap=(.1,.1)); F.rivets([(8.6+2.6*i,-4.3,21.6-1.35*i) for i in range(3)],.5)
        for x,H,r in((-4.4,37.5,1.9),(3.,41,2.2)):        # chimneys climb the back, clear of the hat
            F.cyl((x,12.8,-.8),(x,12.8,H),r); F.cyl((x,12.8,H-2.6),(x,12.8,H),r+.05,r2=r+.9); F.cyl((x,12.8,5),(x,12.8,7),r+.6); F.cyl((x,12.8,18),(x,12.8,19.6),r+.6); F.cut(lambda a,b,c,x=x,r=r,H=H:np.maximum(np.hypot(a-x,b-11.3+0*c)-1e3,-c),(0,0,0),(.1,.1,.1)) if False else None
            F.bx((x,9.8,12),(2.6,7,4),r=.4)
    return F.finish(190000)
def hauler(h):
    """A three-wheeled steam cart: a barrel for a boiler, a bathtub of loot, and one very small driver."""
    F=Fig(0,60,h,433,flat=True,wide=26,deep=48); r=np.random.default_rng(8)
    # rear wheels and front roller
    for s in(-1,1):
        F.cyl((s*13,17,9.6),(s*20,17,9.6),10.4,bev=.6)
        for a in [q for q in np.arange(14)*2*np.pi/14 if 9.6+10.4*np.sin(q)>6]: F.bx((s*16.5,17+10.4*np.cos(a),9.6+10.4*np.sin(a)),(7.,1.6,1.6),(0,np.degrees(a),0),r=.2)
        F.put(lambda x,y,z:np.abs(np.hypot(y-17,z-9.6)-7.6)-.35,(s*20,17,9.6),10,mode='eng',dep=.6); F.cyl((s*19,17,9.6),(s*21.2,17,9.6),3.2); F.rivets([(s*20,17+5.6*np.cos(a),9.6+5.6*np.sin(a)) for a in np.arange(0,6.2,1.047)],.75)
    F.cyl((-19,17,9.6),(19,17,9.6),3.); F.cyl((-9.5,-32,9),(9.5,-32,9),9.8,bev=.7)
    for x in(-6,-2,2,6): F.put(lambda X,Y,Z,x=x:np.abs(X-x)-.3,(x,-32,9),11,mode='eng',dep=.5)
    for s in(-1,1): F.bx((s*11.2,-26,10),(2.6,20,3.6),r=.3); F.cyl((s*9,-32,9),(s*13,-32,9),2.4); F.put(lambda X,Y,Z,s=s:np.maximum(np.maximum(np.abs(X-s*11.2)-1.3,Z-9),np.maximum(-(Y+29.4)+0*Z,Y+16-0*Z)),(s*11.2,-23,4),13)
    F.bx((0,4,7.4),(25,50,14.8),r=.5)                                              # frame
    F.put(lambda X,Y,Z:np.abs(Z-10.6)-.3,(0,4,10),36,mode='eng',dep=.45); F.rivets([(s*12.5,y,12.6) for s in(-1,1) for y in range(-18,8,4)],.55)
    # barrel boiler lying across the frame, front to back
    F.loft([(-10.2,0,0,7.2,7.2),(-6,0,0,8.4,8.4),(0,0,0,8.9,8.9),(6,0,0,8.4,8.4),(10.2,0,0,7.2,7.2)],.1) if False else None
    with at(F,(0,-11,21.4),0,90): 
        F.loft([(-10.5,0,0,7.2,7.2),(-6,0,0,8.4,8.4),(0,0,0,8.9,8.9),(6,0,0,8.4,8.4),(10.5,0,0,7.2,7.2)],.1); F.put(lambda X,Y,Z:np.abs(((np.arctan2(Y,X)*10/np.pi)%1)-.5)*np.hypot(X,Y)*.314-.2,(0,0,0),14,mode='eng',dep=.45)
        for z in(-8.4,-3.6,3.6,8.4): F.put(lambda X,Y,Z,z=z:np.abs(Z-z)-.75,(0,0,z),10,mode='emb',dep=.6)
    F.bx((0,-11,15.6),(15,20,6),r=.4); F.cyl((0,-20,21.4),(0,-22.4,21.4),4.6); F.ring((0,-22.2,21.4),3.4,.7); F.cyl((0,-22,21.4),(0,-23.6,21.4),1.2)
    F.cyl((0,-15.5,28),(0,-15.5,44),2.6); F.cyl((0,-15.5,42.4),(0,-15.5,45.4),2.6,r2=4.); F.cyl((0,-15.5,45.3),(0,-15.5,47.),4.,r2=3.7); F.cut(lambda X,Y,Z:np.maximum(np.hypot(X,Y+15.5)-2.7,45-Z),(-5,-21,44),(5,-10,49)); F.bx((0,-17.6,35),(3.6,1.8,4),(0,0,12),r=.2); F.rivets([(-1.2,-18.5,36.4),(1.2,-18.5,36.1),(-1.4,-18.5,33.9),(.9,-18.5,33.5)],.4)
    F.cyl((0,-7,28),(0,-7,32.6),2.2); F.ell((0,-7,32.6),(2.2,2.2,1.6),k=.1); F.chain([(6.6,-8,24),(9.6,-6,20),(10.4,0,15.5)],(1.2,1.2,1.2),.1)
    # bathtub
    F.loft([(13,0,17,9.5,11.5),(17,0,17,11.6,13.4),(26,0,17,13.4,15.4),(28.2,0,17,14.4,16.4),(29.4,0,17,14.4,16.4)],.2,'square'); F.put(lambda X,Y,Z:np.maximum(((X/12.6)**4+((Y-17)/14.6)**4)**.25*12.6-12.6,27.4-Z),(0,17,30),17,mode='cut')
    F.put(lambda X,Y,Z:np.maximum(np.abs(np.abs(X)-5.5)-1.,Y*0-1),(0,17,21),19,mode='emb',dep=.4); F.rivets([(s*x,1.4 if z<22 else .9,z) for s in(-1,1) for x in(5.5,) for z in(17.5,21.5,25.)],.6)
    G=[(-6,9,28.6),(5,8,28.6),(-5,22,29),(6,20,28.8),(0,15,30.5),(0,26,28.6),(8,28,28.),(-9,15,28)]
    F.loft([(24,0,17,12.4,14.4),(28,0,17,11.8,13.6),(33,0,17,7,8.6),(35.5,0,18,3,4)],.5)
    for i,(x,y,z) in enumerate(G): block(F,(x,y,z),(8.6,6.8,6.),(r.uniform(0,90),r.uniform(-20,20),r.uniform(-14,14)),r,.2)
    F.cyl((-3,20,28),(-7.5,25,40),1.4); F.cyl((-7.1,24.6,38.8),(-7.6,25.1,40.3),2.); crate(F,(4.4,18,30.6),(8.4,8.4,7.6),24,r); F.loft([(29,-6.,11,3.4,3.4),(31,-6.,11,3.7,3.7),(35,-6.,11,3.,3.),(37.4,-6.,11,1.5,1.5),(39,-6.,11,1.9,1.9)],.1); F.ring((-5,30,31),3.6,.9,(20,-35,0))
    # driver, on a crate between boiler and tub
    F.bx((0,1.6,18),(12,7,8),r=.4); 
    with at(F,(0,1.6,20.4),0,0,0,.92):
        F.loft([(0,0,0,4.2,3.8),(4,0,-.1,4.1,3.9),(8.5,0,-.5,3.2,3.2),(12,0,-.6,3.1,3.1)],.4); eyes(F,10.6,-3.5,1.3,.95); mouth(F,8.,-3.5,1.8,.7,2)
        with at(F,(0,-.6,0)): cap(F,12.2,7.,6.4,17,(-6,-6))
        for s in(-1,1): F.chain([(s*3.2,-.4,7),(s*4.8,-3.,5.4),(s*3.,-5.6,7.6)],(1.2,1.1,1.2),.3); F.ell((s*3.,-5.8,7.6),(1.4,)*3,k=.1); F.cone((s*4.8,-3.,5.4),(s*3.4,-2.4,1.),1.1,1.,.3)
        F.cyl((0,-6.4,-2),(0,-6.4,7.6),.95); F.ring((0,-6.4,7.6),2.9,.75,(0,90-34,0),k=.1)
    # the spare wheel
    F.bx((0,33,4.6),(20,9,9.2),r=.5); F.cyl((0,31,15.4),(0,36.4,15.4),7.,bev=.6); F.put(lambda X,Y,Z:np.maximum(np.abs(np.hypot(X,Z-15.4)-4.6)-.4,34-Y),(0,36,15.4),8,mode='eng',dep=.7); F.cyl((0,36,15.4),(0,37.6,15.4),2.2); F.bx((0,31,14),(6,6,14),r=.3)
    for i in range(10): a=i*np.pi/5; F.bx((7*np.cos(a),33.7,15.4+7*np.sin(a)),(1.5,5,1.5),(0,0,-np.degrees(a)),r=.2)
    return F.finish(330000)
