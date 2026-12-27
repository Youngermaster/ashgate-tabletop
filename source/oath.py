"""The Oathbound: the last watch of the cathedral. Heavy plate, long cloaks, and a small bell on every helmet."""
import sys; sys.path.insert(0,'gen'); from body import *
def helm(F,z=27.2,y=-1.2,yaw=0,s=1.):
    with at(F,(0,y,z),yaw,0,0,s):
        F.loft([(-1.2,0,.1,2.3,2.5),(.6,0,0,2.75,3.05),(4.6,0,0,2.85,3.2),(6.4,0,.1,2.4,2.7),(7.2,0,.2,1.5,1.7)],.15,'square')
        F.put(lambda x,y,z:np.maximum(np.abs(z-3.9)-.38,y+.6),(0,-2,3.9),3.4,mode='eng',dep=.8); F.put(lambda x,y,z:np.maximum(np.minimum(np.abs(x)-.5,np.abs(z-5.3)-.3),y+.2),(0,-2,3),5,mode='emb',dep=.35); F.put(lambda x,y,z:np.maximum(np.abs(z-3.9)-.36,np.abs(np.abs(x)-1.6)-1.),(0,-2.8,3.9),3,mode='eng',dep=.9)
        for a in(-1,1):
            for i in range(3): F.put(lambda x,y,z,a=a,i=i:np.hypot(x-a*(1.1+.0*i),z-2.3+.9*i)-.27,(a*1.1,-3,2.3-.9*i),1.,mode='eng',dep=.6)
        F.loft([(7.,0,.2,1.5,1.5),(7.5,0,.2,1.35,1.35),(8.6,0,.2,.85,.85),(9.4,0,.2,.55,.55)],.05)          # the little bell
def torso(F):
    F.loft([(12.5,0,0,3.7,2.9),(15.5,0,-.1,3.9,3.),(21,0,-.5,5.4,3.9),(24.5,0,-.3,5.4,3.6),(26.4,0,-.2,3.1,2.9)],.2,'square')
    F.put(lambda x,y,z:np.maximum(np.abs(x)-.3,np.maximum(y,np.abs(z-20.4)-4)),(0,-3,20),6,mode='emb',dep=.45); F.put(lambda x,y,z:np.abs(z-17.2+.35*np.abs(x))-.3,(0,0,17),7,mode='eng',dep=.45); F.put(lambda x,y,z:np.abs(z-14.2)-.95,(0,0,14.2),6,mode='emb',dep=.6); F.bx((0,-3.7,14.2),(2.2,1.2,2.3),r=.3)
    F.loft([(25.2,0,-.5,3.5,3.4),(27.4,0,-.7,2.6,2.7)],.1)                            # gorget
def pauldron(F,s,cand=False):
    x=s*6.2; F.ell((x,-.2,24.3),(3.2,3.6,3.1),(0,0,s*18),k=.1); F.put(lambda a,y,z:np.abs(z-23.+.33*s*(a-x))-.32,(x,-.2,23.5),4.4,mode='eng',dep=.5); F.put(lambda a,y,z:np.abs(z-21.9+.33*s*(a-x))-.5,(x,-.2,22),4.2,mode='emb',dep=.4); F.put(lambda a,y,z:np.maximum(np.abs(y+.2)-.45,24.-z),(x,-.2,25.5),3.8,mode='emb',dep=.4)
def leg(F,s,y=0,out=2.7):
    F.bx((s*out,y-1.3,1.),(3.2,5.4,2.9),(-s*10,0,0),r=.8,k=.3); F.loft([(0,s*out,y,1.9,2.),(3,s*out,y,1.65,1.8),(7,s*out*.97,y,2.2,2.3),(9.2,s*out*.95,y-.1,2.1,2.2),(13.5,s*2.1,0,2.4,2.6)],.3); F.ell((s*out*.96,y-1.7,8.9),(1.5,1.3,1.9),k=.1); F.put(lambda a,b,c:np.maximum(np.abs(a-s*out)-.28,np.maximum(np.abs(c-4.7)-2.6,b-y)),(s*out,y-2,4.7),3.6,mode='emb',dep=.4)
def skirt(F): # tassets and mail: starts narrow, so its edge carries itself
    F.loft([(7.4,0,.5,3.6,2.2),(9.2,0,.2,5.2,3.6),(13.6,0,0,4.2,3.2)],.15,'square'); 
    for i in range(3): F.put(lambda x,y,z,i=i:np.abs(z-9.6-1.3*i)-.24,(0,0,11),7,mode='eng',dep=.4)
    F.put(lambda x,y,z:np.maximum(np.abs(x)-1.9,np.maximum(y,np.abs(z-10.2)-3.6)),(0,-3,10),6,mode='emb',dep=.6)
def cloak(F,ph=0.,w=1.):
    F.loft([(0,0,4.2,7.*w,3.4),(6,0,3.7,6.3*w,3.0),(14,0,2.9,5.6*w,2.5),(21,0,2.4,5.9,2.4),(25.5,0,1.7,4.6,2.6)],.3,fold=(9,.62,ph,23),cut=lambda x,y,z:(1.4+.035*z)-y)
def arm(F,P,to=None,g=1.):
    A,B,C=[V(*p) for p in P]; F.cone(A,B,1.7*g,1.5*g,.1); F.cone(B,C,1.55*g,1.25*g,.1); F.cyl(B+(C-B)*.3,B+(C-B)*.86,1.55*g,r2=1.95*g); F.ell(B,(1.75*g,)*3,k=.1); F.ell(B+(B-C)*.12,(1.2*g,)*3,k=.1); F.bx(C,(2.8*g,2.7*g,2.7*g),r=.8,k=.15)
    if to is not None:                       # the edge of the cloak falls over the elbow to the ground
        x,y,z=B; F.loft([(0,x*.84,y+4.9,2.3*g,1.5*g),(z-9,x*.9,y+3.6,2.1*g,1.5*g),(z-3.5,x*.97,y+1.6,1.9*g,1.7*g),(z+.5,x*.99,y+.8,1.7*g,1.6*g),(23.5,x*.86,y+1.8,1.3*g,1.5*g)],.8,fold=(5,.35,x,20))
def window_shield(F,c,yaw,W=5.4,H=19.5,pitch=-5):
    """A tall shield with the outline of a cathedral window."""
    with at(F,c,yaw,pitch):
        d=lambda u,v:sd_arch(u,v,0,2*W,0,H*.52,1.02); F.plate(d,(0,0,0),1.9,H,bow=.045); F.plate(lambda u,v:np.abs(d(u,v)+.65)-.65,(0,0,0),6,H,mode='emb',dep=.45,bow=.045)
        l=lambda u,v:np.minimum(np.minimum(sd_arch(u,v,-W*.42,W*.62,2.2,H*.42,1.15),sd_arch(u,v,W*.42,W*.62,2.2,H*.42,1.15)),np.hypot(u,v-H*.695)-W*.27); F.plate(lambda u,v:l(u,v),(0,0,0),6,H,mode='eng',dep=.55,bow=.045)
def knight(F,ph,yaw):
    leg(F,-1,-.6); leg(F,1,.5); skirt(F); torso(F); cloak(F,ph); helm(F,yaw=yaw)
    for s in(-1,1): pauldron(F,s)
def watch_a(h):
    """Behind a window-shaped shield, with the bell hammer resting on the ground."""
    F=Fig(32,46,h,420,'pave')
    with at(F,(0,.8,0),10):
        knight(F,.4,14); arm(F,[(6.4,-.6,23),(8.,-2.6,17.6),(4.8,-6.1,16.6)],to=(5.3,3.,9.5)); window_shield(F,(4.6,-8.2,-.6),12)
        arm(F,[(-6.4,-.6,23),(-8.4,-2.2,17.6),(-7.2,-6.2,18.4)],to=(-5.3,3.,9.5)); F.cyl((-7.2,-6.4,2),(-7.2,-6.4,21),.85); F.bx((-7.2,-6.4,1.9),(4.6,4.6,5.4),r=.5); F.put(lambda x,y,z:np.abs(z-1.9)-.5,(-7.2,-6.4,1.9),4,mode='emb',dep=.4); F.ell((-7.2,-6.4,21.2),(1.25,)*3,k=.1)
    return F.finish(150000)
def watch_b(h):
    """The lamplighter: a house-shaped lantern on a pole, and a book on the belt."""
    F=Fig(32,54,h,421,'pave')
    with at(F,(1.,1.,0),-8):
        knight(F,1.7,-16); L=(-8.6,-4.8); arm(F,[(-6.4,-.6,23),(-8.8,-1.6,18.2),(L[0],L[1],22.4)],to=(-5.3,3.,9.5)); F.cyl((*L,-.8),(*L,31.5),.9); F.cyl((*L,-.8),(*L,2),1.9,r2=1.1)
        F.loft([(29.6,*L,1.,1.),(32.6,*L,3.2,3.2),(33.3,*L,3.2,3.2)],.05,'square',lin=True); F.loft([(33.2,*L,2.7,2.7),(39,*L,2.7,2.7)],.05,'square')
        F.put(lambda x,y,z:np.minimum(sd_arch(x-L[0],z,0,3.2,34,36.,1.1),sd_arch(y-L[1],z,0,3.2,34,36.,1.1)),(*L,36),5,mode='eng',dep=.9); F.put(lambda x,y,z:np.maximum(np.minimum(np.abs(x-L[0]),np.abs(y-L[1]))-.35,np.abs(z-36)-2.6),(*L,36),5,mode='emb',dep=.45)
        F.loft([(38.6,*L,2.8,2.8),(39.4,*L,3.4,3.4),(44.6,*L,.45,.45)],.05,'square',lin=True); F.ell((*L,44.9),(.8,)*3,k=.1)
        arm(F,[(6.4,-.6,23),(7.9,-2.,17.4),(3.6,-5.,16.2)],to=(5.3,3.,9.5)); F.bx((2.6,-4.9,14.),(4.4,2.4,5.6),(12,0,-10),r=.3); F.bx((2.6,-5.2,14.),(3.6,2.4,.9),(12,0,-10),r=.2,mode='emb',dep=.5); F.cone((4.,-4.4,11.6),(3.4,-2.2,8.4),1.2,.4,.2)
    return F.finish(150000)
def bell(F,c,r,H,k=.1):
    x,y,z=c; F.loft([(z,x,y,r*1.,r*1.),(z+H*.06,x,y,r*1.03,r*1.03),(z+H*.22,x,y,r*.84,r*.84),(z+H*.55,x,y,r*.64,r*.64),(z+H*.84,x,y,r*.56,r*.56),(z+H,x,y,r*.22,r*.22)],k)
    for q in(.2,.27,.74): F.put(lambda a,b,e,q=q:np.abs(e-z-H*q)-.3,(x,y,z+H*q),r*1.3,mode='emb',dep=.4)
def candle(F,x,y,z,H,r=.8): F.cyl((x,y,z-1),(x,y,z+H),r); F.cone((x+r*.8,y,z+H-.6),(x+r*.9,y,z+H*.35),.33,.4,.2); F.cone((x,y,z+H),(x,y,z+H+1.4),.55,.18,.1)
def bellringer(h):
    """The last bell of the city, on the back of its keeper. Candles on both shoulders."""
    F=Fig(40,66,h,422,'pave')
    with at(F,(0,-2.2,0),6,0,0,1.24):
        leg(F,-1,-.8,3.4); leg(F,1,.6,3.4); skirt(F); torso(F); F.loft([(0,0,5.4,7.2,4.6),(8,0,5.6,6.4,5.0),(12.8,0,6.9,6.7,6.5)],.3,fold=(11,.6,.3,13),cut=lambda x,y,z:1.8-y); cloak(F,.3,1.)
        bell(F,(0,7.,12.4),6.6,13.6); helm(F,yaw=0)
        F.bx((0,3.2,27.),(15.5,3.,2.4),r=.3); F.bx((0,6.2,27.),(4.2,7.4,2.6),r=.3); F.bx((0,7.,25.6),(2.6,2.6,3),r=.3)       # the yoke
        for s in(-1,1): F.cyl((s*7.,3.2,18.5),(s*7.,3.2,28.8),.95); F.cone((s*7.,3.2,19),(s*5.,2.6,13),1.,.4,.2)
        for s in(-1,1): 
            pauldron(F,s); 
            for x,y,H in((4.9,-1.2,3.2),(6.7,.4,4.6),(7.3,-1.9,2.1)): candle(F,s*x,y,26.2 if x<7 else 25.4,H,.75)
        arm(F,[(6.4,-.6,23),(8.4,-2.8,17.4),(2.0,-6.6,16.6)],to=(5.4,3.4,8.5),g=1.1); arm(F,[(-6.4,-.6,23),(-8.4,-2.8,18.4),(-1.2,-6.6,19.4)],to=(-5.4,3.4,8.5),g=1.1)
        F.cyl((0.2,-7.,4),(.2,-7.,23.4),1.); F.bx((.2,-7.,2.6),(9.4,5.6,6.6),r=.6); F.put(lambda x,y,z:np.maximum(np.abs(np.abs(x-.2)-3.2)-.55,-.4-z),(.2,-7,2.6),7,mode='emb',dep=.45); F.put(lambda x,y,z:np.abs(np.hypot(x-.2,z-2.7)-1.5)-.35,(.2,-9.6,2.6),2.4,mode='emb',dep=.45); F.ell((.2,-7.,23.6),(1.5,)*3,k=.1)
    return F.finish(190000)
def spokes(F,x,y,z,r,s,n=8):
    with at(F,(x,y,z)):
        F.put(lambda a,b,c:np.maximum(np.hypot(b,c)-r*.76,np.maximum(1.5-np.hypot(b,c)*1. if False else r*.3-np.hypot(b,c),.62-np.abs(((np.arctan2(c,b)*n/2/np.pi)%1)-.5)*np.hypot(b,c)*2*np.pi/n*-1-np.hypot(b,c)*np.pi/n)),(0,0,0),r,mode='eng',dep=1.1)
        F.cyl((s*-1,0,0),(s*1.1,0,0),r*.2); 
        for i in range(n): a=i*2*np.pi/n; F.rivets([(s*.05,r*.88*np.cos(a),r*.88*np.sin(a))],.5)
def pilgrim_engine(h):
    """A steam tractor with a chapel for a body: boiler in front, bell tower behind. It carries people, not guns."""
    F=Fig(0,74,h,423,flat=True,wide=24,deep=50); wh=8.2; r=9.
    F.bx((0,0,8.),(25,76,20),r=.6)                                                                   # frame, down to the bed
    for s in(-1,1):
        for y in(-25,-2,21): F.cyl((s*11.8,y,wh),(s*18.,y,wh),r,bev=.5); spokes(F,s*18.,y,wh,r,s)
        F.bx((s*14.6,-2,18.2),(8.4,68,2.2),r=.3); F.put(lambda x,y,z,s=s:np.maximum(np.maximum((s*x-12.3-(z-10.8))*.707,np.maximum(z-18,8-s*x)),np.abs(y+2)-33.6),(s*13,-2,14),37); F.put(lambda x,y,z:np.abs(((y+100)%4)-2)-.22,(s*15,-2,19.3),36,mode='eng',dep=.35)
        F.rivets([(s*18.8,y,18.2) for y in range(-34,32,5)],.5)
    # chapel
    hw=11.6; F.bx((0,5,24.5),(2*hw,38,14),r=.3)
    roof=lambda x,y,z:np.maximum(np.maximum((np.abs(x)*1.12+(z-31.4)-hw*1.12-1.3)*.66,30.2-z-0*x),np.abs(y-5)-19.6); F.put(roof,(0,5,38),26)
    F.put(lambda x,y,z:np.maximum(np.maximum(np.abs(((z-31)%2.7)-1.35)-1.1,-99),np.maximum(31.8-z,np.abs(y-5)-19)),(0,5,38),26,mode='emb',dep=.0)
    F.put(lambda x,y,z:np.maximum(np.minimum(np.abs(((z-31.6)%2.9)-1.45)-.2,np.maximum(np.abs(((y+2.2*(np.floor((z-31.6)/2.9)%2)+100)%4.4)-2.2)-.2,-99)),np.maximum(32.2-z,np.maximum(np.abs(y-5)-19,z-43.4))),(0,5,38),26,mode='eng',dep=.45)
    F.bx((0,5,44.6),(1.8,39.4,2.),r=.3)
    for s in(-1,1):
        for y in(-6.6,5,16.6):
            d=lambda a,b:sd_arch(a,b,y,6.6,21.4,26.2,1.1); F.put(lambda X,Y,Z,d=d:np.abs(d(Y,Z)-.45)-.5,(s*hw,y,26),8,mode='emb',dep=.6); F.put(lambda X,Y,Z,d=d,y=y:np.maximum(d(Y,Z),-np.minimum(np.abs(Y-y)-.38,np.abs(((Z-Y*.0-21.4)%2.9)-1.45)-.25)) if True else 0,(s*hw,y,26),8,mode='eng',dep=.9)
        for y in(-12.6,-.8,10.8,22.6): F.bx((s*(hw+.6),y,25.4),(2.6,2.4,13.),r=.2); F.loft([(31.4,s*(hw+.9),y,1.55,1.5),(33,s*(hw+.9),y,1.55,1.5),(38.4,s*(hw+.9),y,.35,.35)],.05,'square',lin=True)
    # boiler and stack
    F.cyl((0,-10,23.4),(0,-39,23.4),8.6,bev=.8); F.bx((0,-26,16.5),(15,25,9),r=.4)
    for y in(-19,-27,-35.6): F.put(lambda X,Y,Z,y=y:np.abs(Y-y)-.8,(0,y,23.4),12,mode='emb',dep=.6)
    F.ring((0,-39.,23.4),7.,.8); F.put(lambda X,Y,Z:np.maximum(np.hypot(X,Z-23.4)-5.6,1.7-np.hypot(X,Z-23.4)),(0,-39,23.4),7,mode='eng',dep=1.)
    F.put(lambda X,Y,Z:np.maximum(np.hypot(X,Z-23.4)-5.7,np.abs(((np.arctan2(Z-23.4,X)*4/np.pi)%1)-.5)*np.hypot(X,Z-23.4)*.785*-1+np.hypot(X,Z-23.4)*.3927-.42),(0,-39,23.4),7,mode='emb',dep=.9); F.cyl((0,-38,23.4),(0,-40.4,23.4),1.9)
    F.cyl((0,-33.5,30),(0,-33.5,43),2.7,r2=2.5); F.cyl((0,-33.5,42.4),(0,-33.5,47.4),2.5,r2=4.6); F.cyl((0,-33.5,47.3),(0,-33.5,49),4.6,r2=4.3); F.cut(lambda X,Y,Z:np.maximum(np.hypot(X,Y+33.5)-3.2,46-Z),(-5,-39,45),(5,-28,52)); F.put(lambda X,Y,Z:np.abs(Z-35)-.6,(0,-33.5,35),4,mode='emb',dep=.5)
    F.cyl((0,-22.6,30),(0,-22.6,34),2.6); F.ell((0,-22.6,34.),(2.6,2.6,2.),k=.1)
    # plough, to push rubble aside
    F.put(lambda X,Y,Z:np.maximum(np.maximum((np.abs(X)*.75-(Y+48.5+Z*.45))*.7,Y+36),np.maximum(Z-11.5,np.abs(X)-13)),(0,-42,5),20); F.put(lambda X,Y,Z:np.maximum(np.abs(((np.abs(X)+.0)%3.2)-1.6)-.3,np.abs(Z-5.6)-4.6),(0,-44,5),15,mode='eng',dep=.6)
    # bell tower
    F.bx((0,30,24),(19,16,34),r=.4); 
    for x in(-1,1):
        for y in(-1,1): F.bx((x*8.4,30+y*6.9,28),(3.,3.,42),r=.2); F.loft([(48.6,x*8.4,30+y*6.9,1.6,1.6),(50,x*8.4,30+y*6.9,1.6,1.6),(56,x*8.4,30+y*6.9,.35,.35)],.05,'square',lin=True)
    F.bx((0,30,46.5),(19,16,5.6),r=.3); F.bx((0,30,43),(18,15,9),r=.2)
    F.cut(lambda X,Y,Z:sd_arch(X,Z,0,11.,31.5,37.,1.05),(-7,20,30),(7,40,50)); F.cut(lambda X,Y,Z:sd_arch(Y,Z,30,8.6,31.5,38.,1.05),(-12,24,30),(12,36,50)); bell(F,(0,30,31.),3.9,8.4); F.cyl((0,30,38),(0,30,47),.8)
    F.put(lambda X,Y,Z:np.minimum(np.abs(Z-40.9)-0,np.abs(Z-49.)-.7)*1. if False else np.abs(Z-48.4)-.7,(0,30,48.4),16,mode='emb',dep=.6)
    F.loft([(49,0,30,8.6,7.2),(52,0,30,6.4,5.4),(69,0,30,.6,.6)],.05,'square'); F.put(lambda X,Y,Z:np.maximum(np.abs(((Z-50)%2.6)-1.3)-.2,Z-67),(0,30,58),14,mode='eng',dep=.4); F.ell((0,30,69.6),(1.2,)*3,k=.2)
    d=lambda X,Z:sd_arch(X,Z,0,8,8,20,1.1); F.put(lambda X,Y,Z:np.maximum(np.abs(d(X,Z)-.5)-.55,34-Y),(0,38,16),13,mode='emb',dep=.6); F.put(lambda X,Y,Z:np.maximum(np.maximum(d(X,Z),.3-np.abs(X)),34-Y),(0,38,16),13,mode='eng',dep=.7)
    return F.finish(330000)
