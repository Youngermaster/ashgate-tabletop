"""The Buried: what came up with the gate. Faceless, sharp-edged, made like the gate itself."""
import sys; sys.path.insert(0,'gen'); from body import *
def gem(F,x,y,z,s=1.):          # the one glowing part
    F.put(lambda a,b,c:np.maximum((np.abs(a-x)/.8+np.abs(c-z)/1.25-s)*.62,np.abs(b-y)-.9),(x,y,z),1.6*s+1)
def doorhalo(F,y,z,w,h,t=1.7,ang=(0,0,0)):   # a crest shaped like the gate's doorway
    f=lambda u,v:np.maximum(np.maximum(np.abs(u)-w,(-v-(w-np.abs(u))*1.15)*.66),(np.abs(u)-w+(v-h*.55)*.8)*.78)
    F.plate(f,(0,y,z),t,h*1.3,ang);
    g=lambda u,v:np.abs(f(u,v)+1.35)-.32
    F.plate(lambda u,v:g(u,v),(0,y,z),t+4,h*1.3,ang,mode='eng',dep=.45)
def shell(F,s=1.,lean=0.):
    """A robed body of flat planes, split into slabs below the waist."""
    F.loft([(0,0,.6,6.6,6.0),(7,0,.5,5.5,4.9),(16,0,.2,3.7,3.3),(18,0,.1,3.7,3.2),(25.5,0,-.6,6.3,4.3),(27.5,0,-.4,5.0,3.4)],0,'facet')
    for a in(-1,1):                                     # slab joints in the skirt
        F.put(lambda x,y,z,a=a:np.maximum(np.abs(x-a*(1.15+.09*(16-z)))-.33,np.maximum(z-15.5,-z-.2)),(0,0,8),14,mode='eng',dep=.75)
    F.put(lambda x,y,z:np.maximum(np.abs(np.abs(y-.4)-(.7+.05*(16-z)))-.33,z-14.5),(0,0,8),14,mode='eng',dep=.7)
    F.put(lambda x,y,z:np.abs(z-17)-.85,(0,0,17),6,mode='emb',dep=.55)      # belt
    for i in range(3): F.put(lambda x,y,z,i=i:np.maximum(np.abs(z-20.2-1.9*i-.42*np.abs(x))-.28,np.abs(x)-4.4+0*y),(0,-3,22),6,mode='eng',dep=.5)
def mask(F,z=30.2,y=-1.6,s=1.,tilt=8):
    with at(F,(0,y,z),0,-tilt,0,s):
        F.loft([(-3.6,0,-.7,1.1,1.0),(-1.2,0,-.2,2.5,2.4),(1.8,0,.3,2.9,2.8),(4.6,0,1.0,1.9,2.1),(5.6,0,1.2,.9,1.2)],.1,'facet')
        F.put(lambda x,y,z:np.maximum(np.abs(x)-.42,np.abs(z-.7)-2.3),(0,-3,.7),3.2,mode='eng',dep=.9)
        for a in(-1,1): F.put(lambda x,y,z,a=a:np.maximum(np.abs(z-1.2-.5*a*x)-.33,np.abs(a*x-1.5)-.75),(a*1.5,-2.4,1.8),2.2,mode='eng',dep=.6)
def pauldron(F,s,z=26,x=6.3,k=1.):
    with at(F,(s*x,-.2,z),0,0,s*24,k): F.cone((-s*.4,0,-6.4),(0,0,-1.),1.3,3.,.1); F.bx((0,0,0),(5.2,6.2,4.6),r=.25,tap=(.22,.16)); F.put(lambda a,b,c:np.abs(c+.9)-.3,(0,0,0),5,mode='eng',dep=.5)
def arm(F,P,r=(1.8,1.6,1.4),fist=True,to=None):
    """Faceted arm plates, an elbow cop, and a hanging sleeve point that carries the elbow while it prints. to = where the point meets the body."""
    A,B,C=[V(*p) for p in P]; F.cone(A,B,r[0]*.85,r[1]*.85,.1); F.cone(B,C,r[1]*.85,r[2]*.8,.1); F.prism(A+(B-A)*.12,A+(B-A)*.86,r[0],r[1]*1.08); F.prism(B+(C-B)*.2,B+(C-B)*.92,r[1]*.98,r[2]*1.32); F.ell(B,(r[1]*1.12,)*3,k=.1)
    if to is not None: F.cone(B,to,r[1]*1.02,.5,.1)
    if fist: F.bx(P[2],(2.7,2.5,2.7),r=.55,k=.15)
def sleeper_a(h):
    """Walking out of its tomb with its arms crossed, holding a tomb key."""
    F=Fig(32,46,h,410,'tomb');
    with at(F,(0,1.2,0),8,0):
        shell(F); doorhalo(F,3.0,23,4.7,15.5); mask(F); F.cone((0,.2,25),(0,-.4,29),2.1,1.8,.3)
        for s in(-1,1): pauldron(F,s)
        arm(F,[(6.6,-.6,25),(6.6,-3.,18.4),(1.6,-5.7,20.8)],to=(4.4,-1.6,11)); arm(F,[(-6.6,-.6,25),(-6.4,-3.,17.6),(-1.4,-5.3,17.6)],to=(-4.6,-1.6,10))
        F.cone((-1.5,-5.,17),(-1.3,-3.6,10.5),1.3,.8,.3)
        # the key: ring at the top, bit at the bottom, close to the body
        F.cyl((1.2,-6.,6.5),(1.2,-6.,24.2),.85,k=.1); F.ring((1.2,-6.,26.6),2.1,.75); F.bx((-.5,-6.,8.2),(2.8,1.4,1.5),r=.2); F.bx((-.3,-6.,11.2),(2.4,1.4,1.4),r=.2); F.cyl((1.2,-6.,-.6),(1.2,-6.,7),1.5,r2=.85); gem(F,0,-4.9,22.6,1.2)
    return F.finish(130000)
def sleeper_b(h):
    """Holding up a standing lamp cut like a shard."""
    F=Fig(32,50,h,411,'tomb')
    with at(F,(0,1.4,0),-12,0):
        shell(F); doorhalo(F,3.0,23,4.3,14.5);
        with at(F,(0,0,0),14): mask(F)
        F.cone((0,.2,25),(0,-.4,29),2.1,1.8,.3)
        for s in(-1,1): pauldron(F,s)
        arm(F,[(-6.6,-.6,25),(-8.4,-1.4,18.8),(-8.7,-4.6,23.6)],to=(-4.6,-.6,10)); arm(F,[(6.6,-.6,25),(7.0,-1.6,18.2),(2.9,-4.7,17.6)],to=(4.8,-.8,10))
        F.cone((2.9,-4.5,17),(2.6,-3.4,11),1.25,.8,.3); F.cyl((-8.7,-4.9,-.8),(-8.7,-4.9,30),.95,k=.1); F.cyl((-8.7,-4.9,-.8),(-8.7,-4.9,3.4),2.2,r2=1.)
        # a lantern: a six-sided cage, a roof and a ring
        L=(-8.7,-4.9); F.loft([(28.4,*L,.9,.9),(31.2,*L,3.3,3.3),(32.,*L,3.3,3.3)],.05,'facet'); F.loft([(31.9,*L,2.5,2.5),(37.,*L,2.7,2.7)],.05,'facet')
        F.put(lambda x,y,z:np.maximum(np.minimum(np.abs(x-L[0]),np.abs(y-L[1]))-1.05,np.abs(z-34.4)-1.9),(*L,34.4),4.5,mode='eng',dep=1.); F.loft([(36.9,*L,3.2,3.2),(37.6,*L,3.4,3.4),(41.,*L,.9,.9)],.05,'facet'); F.ring((*L,41.9),1.25,.5); gem(F,0,-4.6,22.6,1.2)
    return F.finish(130000)
def doorward(h):
    """The doorkeeper: twice as heavy, behind a slab of the gate that stands on the ground."""
    F=Fig(40,62,h,412,'tomb')
    with at(F,(1.5,2.5,0),14,0,0,1.34):
        shell(F); F.loft([(20,0,1.4,5.2,4.6),(27,0,1.8,7.8,5.6),(31,0,2.4,5.2,3.8)],0,'facet'); doorhalo(F,5.2,22,5.4,17.5,2.); mask(F,29.6,-3.4,1.0,14)
        for s in(-1,1): pauldron(F,s,27.4,7.6,1.25)
        for s in(-1,1): F.loft([(29,s*7.4,.4,1.5,1.5),(33.5,s*8.,.4,.35,.35)],.1,'facet')
        arm(F,[(7.8,-.6,25),(9.,-1.6,17.4),(8.4,-5.8,17.2)],(2.4,2.1,1.8),to=(5.,-.6,9)); arm(F,[(-7.8,-.6,25),(-9.2,-1.6,18),(-8.8,-4.4,21.4)],(2.4,2.1,1.8),to=(-5,-.6,10))
        # the key staff
        F.cyl((-8.8,-4.7,-.8),(-8.8,-4.7,31),1.05); F.ring((-8.8,-4.7,34.4),3.,1.0); F.bx((-6.8,-4.7,4.),(4.2,1.8,1.8),r=.2); F.bx((-7.1,-4.7,7.6),(3.4,1.8,1.7),r=.2); F.cyl((-8.8,-4.7,-.8),(-8.8,-4.7,2.4),2.,r2=1.05)
    with at(F,(6.2,-9.5,-.7),14,-4):         # the slab
        d=lambda u,v:np.maximum(np.maximum(np.abs(u)-7.6,-v),(np.abs(u)-7.6+(v-23)*.8)*.78)
        F.plate(d,(0,0,0),3.,36,bow=.022); F.plate(lambda u,v:np.abs(d(u,v)+1.7)-.42,(0,0,0),9,36,mode='eng',dep=.6,bow=.022)
        def c(u,v): u=np.abs(u); q=np.minimum(np.maximum(np.abs(u-3.1)-.36,np.abs(v-7.2)-4.6),np.maximum(np.abs(v-11.8-0*u)-.36,np.abs(u-1.55)-1.6)); q=np.minimum(q,np.maximum(np.abs(u)-.36,np.abs(v-14.6)-2.9)); e=np.hypot(u,v-20.6); return np.minimum(q,np.maximum(np.abs(e-2.9)-.42,(np.abs(u)<.9)*1.*(v>20.6)))
        F.plate(c,(0,0,0),9,36,mode='eng',dep=.65,bow=.022); F.put(lambda x,y,z:np.maximum(np.abs(x)+np.abs(z-20.6)*.8-1.3,np.abs(y+1.4)-.9),(0,-1.4,20.6),2.5)
    return F.finish(95000)
def locksmith(h):
    """A six-legged machine climbing up through the paving, on a stalk of black shards."""
    F=Fig(60,56,h,413,'tomb',PAIR(16),4); r=np.random.default_rng(3)
    hub=30.
    F.loft([(0,0,2,10.5,9.5),(10,0,2,7.0,6.4),(17,0,1,5.4,5.),(21,0,1,6.2,6.),(24,0,.4,8.4,8.8),(28,0,0,11.,12.),(32,0,0,11.5,13.),(37.5,0,1,7.2,8.5),(41,0,2,3.2,4.)],0,'facet')
    for i in range(7):
        a=i*.9+.3; F.loft([(-1,9.*np.cos(a),2+8.5*np.sin(a),3.1,2.6),(r.uniform(9,17),6.*np.cos(a),2+5.6*np.sin(a),.5,.5)],.1,'facet')
    F.put(lambda x,y,z:np.abs(z-30.6)-.5,(0,0,30.6),16,mode='eng',dep=.8)
    for a in(-1,1): F.put(lambda x,y,z,a=a:np.maximum(np.abs(a*x-3.4-.28*(z-31))-.36,np.maximum(31.6-z,z-40)),(0,0,35),14,mode='eng',dep=.6)
    # face: one ring-shaped eye
    F.cyl((0,-7,32),(0,-14.2,32),6.4,r2=5.2,k=.1); F.ring((0,-14.,32),3.9,1.05,k=.05); F.cyl((0,-12,32),(0,-15.2,32),1.5,k=.05); F.put(lambda x,y,z:np.maximum(np.abs(((np.arctan2(z-32,x)*4/np.pi)%1)-.5)*np.hypot(x,z-32)*.785-.33,np.abs(np.hypot(x,z-32)-5.6)-.5),(0,-14,32),8,mode='eng',dep=.8)
    for s in(-1,1):
        for j,(a,L,kz) in enumerate(((-38,24.5,40),(4,26,43),(44,25,39))):
            c,q=np.cos(np.radians(a))*s,np.sin(np.radians(a)); P=lambda d,z:(c*d,1+q*d,z); knee=P(L*.74,kz); foot=P(L*1.02,-.8)
            F.prism(P(6,26),knee,4.,2.7); F.ell(knee,(3.,3.,3.),k=.1); F.prism(P(L*.74,kz-.5),P(L*.92,17),3.,2.3); F.prism(P(L*.89,20),foot,2.8,.9)
            with at(F,knee,np.degrees(np.arctan2(q,c))): F.loft([(-7,2.3,0,2.2,2.),(0,1.4,0,3.6,3.),(8,2.,0,.45,.45)],.1,'facet'); F.put(lambda x,y,z:np.maximum(np.abs(y)-.4,np.abs(z+1.)-3.6),(3,0,-1),5,mode='eng',dep=.6)
    # two folded tool arms under the face, resting on the shards
    for s in(-1,1): F.chain([(s*5,-7,26),(s*6.5,-11.5,18),(s*3,-12.5,9),(s*3.2,-13,-.5)],(1.7,1.6,1.3,1.1),.1); F.ell((s*6.5,-11.5,18),(2.,2.,2.),k=.1)
    doorhalo(F,8,33,6.2,18,2.2); gem(F,0,-6.9,39.4,1.5)
    return F.finish(100000)
