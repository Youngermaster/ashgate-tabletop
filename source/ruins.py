import sys; sys.path.insert(0,'gen'); from stone import *
LEDGE=60.          # top of the inside ledges: the upper floor lies here
FT=5.0             # floor thickness
JA=[(76,14),(14,60),(64,56)],[(28,14),(14,28)]            # each floor: magnets at three points, pegs at two
JB=[(-66,14),(-14,50),(-54,50)],[(-28,14),(-14,28)]
def joint(F,J):
    for x,y in J[0]: pocket(F,x,y,LEDGE)
    for x,y in J[1]: peg(F,x,y,LEDGE)
def under(F,J):
    for x,y in J[0]: lid(F,x,y); pocket(F,x,y,0,False)
    for x,y in J[1]: lid(F,x,y,PEG_H+.6+ROOF,PEG_D/2+1.6); pocket(F,x,y,0,False,PEG_D+.8,PEG_H+.6)
def pier(F,x,y,steps,z=((9.5,34),(8.2,66),(6.8,118))):
    for s,z1 in steps or z:
        F.add(lambda X,Y,Z,s=s,z1=z1:np.maximum(np.maximum(np.maximum(np.abs(X-x),np.abs(Y-y))-s+.35*np.clip(1-np.abs((Z%8.2)-4.1)/.6,0,1),(Z-z1)+1.2*(np.maximum(np.abs(X-x),np.abs(Y-y))-s+3)),-Z-1),(x-14,y-14,-1),(x+14,y+14,z1+6),.3)
def ruin_a(h):
    F=Field((-14,-14,0),(134,110,132),h,7); r=F.rng
    ground(F,[(-10,-10),(60,-12),(126,-9),(130,18),(120,32),(96,46),(78,66),(60,86),(44,103),(14,106),(-9,100),(-12,40)],2.6,r)
    ta=lambda u: 124-.1*u if u<27 else (94 if u<36 else (71 if u<104 else 30))
    tb=lambda u: 122-.12*u if u<27 else (90 if u<33 else (72 if u<66 else 44-.4*(u-66)))
    wall(F,(0,0),0,122,130,8.,ta,[dict(c=38,w=21,v0=13,spring=36,tracery=True),dict(c=38,w=20,v0=76,spring=96),dict(c=85,w=28,v0=2.6,spring=32,sharp=1.05)],seed=3,ledge=LEDGE+.6,courses=(60,),buttress=((61,11,9,66),))
    wall(F,(0,0),90,102,130,8.,tb,[dict(c=40,w=21,v0=13,spring=36,tracery=True),dict(c=38,w=20,v0=76,spring=96)],seed=5,ledge=LEDGE+.6,courses=(60,),buttress=((64,11,9,58),),inner=-1)
    pier(F,2,2,None); column(F,64,56,2.,LEDGE+.6)
    heap(F,(113,17),13,8,r,40,4.6,2.,(1.05,.95)); heap(F,(20,90),13,7,r,34,4.4,2.,(.9,1.1)); heap(F,(15,15),10,4,r,16,3.4,2.); heap(F,(60,-7),6,3,r,10,2.6,1.)
    for c,s,a in(((80,34,4.),(15,8,6.5),(25,8,-6)),((44,78,4),(13,8,6.5),(-40,-9,5))): block(F,c,s,a,r)
    F.rough(.3,5); F.rough(.12,1.8); F.fill_under(); flat_above(F,(8.4,8.4),(84,72),LEDGE,5)
    joint(F,JA)
    return F,220000
def floor_piece(poly,pockets,h,seed,cols=()):
    F=Field((0,0,0),(100,92,8),h,seed); r=F.rng; ground(F,poly,FT-.4,r,(14,14),True,-.15)
    F.rough(.18,3); F.cut(lambda X,Y,Z:Z*1.,(-9,-9,-2),(120,120,.01))
    under(F,pockets); return F
def floor_a(h):
    F=floor_piece([(10.2,10.2),(82.5,10.2),(82,22),(75,34),(76,58),(66,66),(50,63),(36,74),(10.2,75)],JA,h,21); return F,90000
def ruin_b(h):
    """A smaller corner with a doorway: the mirror hand of ruin A."""
    F=Field((-104,-14,0),(14,92,108),h,17); r=F.rng
    ground(F,[(10,-10),(-40,-12),(-96,-9),(-100,16),(-88,30),(-70,38),(-58,58),(-46,80),(-16,87),(9,84),(12,30)],2.6,r)
    ta=lambda u: 40-.12*u if u<20 else (71 if u<72 else 100)
    tb=lambda u: 100-.1*u if u<26 else (70 if u<54 else 34-.3*(u-54))
    wall(F,(-94,0),0,94,106,8.,lambda u:ta(u),[dict(c=62,w=30,v0=2.6,spring=33,sharp=1.02)],seed=31,ledge=LEDGE+.6,courses=(60,),buttress=((38,11,9,60),))
    wall(F,(0,0),90,84,106,8.,tb,[dict(c=38,w=21,v0=13,spring=36,tracery=True)],seed=33,ledge=LEDGE+.6,courses=(60,),buttress=((62,11,9,44),),inner=1)
    pier(F,-2,2,((9.5,30),(8.2,64),(6.8,94))); column(F,-54,50,2.,LEDGE+.6)
    heap(F,(-86,14),12,8,r,36,4.6,2.); heap(F,(-22,74),11,6,r,26,4.2,2.); heap(F,(-14,14),9,4,r,14,3.2,2.); block(F,(-66,30,4),(14,8,6.5),(-20,8,6),r)
    F.rough(.3,5); F.rough(.12,1.8); F.fill_under(); flat_above(F,(-73,8.4),(-8.4,62),LEDGE,5)
    joint(F,JB)
    return F,180000
def floor_b(h):
    F=Field((-84,0,0),(0,70,8),h,41); r=F.rng; ground(F,[(-10.2,10.2),(-74,10.2),(-72,24),(-63,32),(-66,54),(-52,60),(-38,56),(-26,64),(-10.2,63)],FT-.4,r,(14,14),True,-.15); F.rough(.18,3)
    F.cut(lambda X,Y,Z:Z*1.,(-120,-9,-2),(20,120,.01))
    under(F,JB)
    return F,80000
def facade(h):
    """The front of the cathedral: one great window between two buttresses. It stands alone and blocks a line of sight."""
    F=Field((-14,-26,0),(174,34,152),h,51); r=F.rng; L=160
    ground(F,[(-8,-20),(40,-22),(110,-20),(166,-18),(169,8),(160,26),(120,24),(84,29),(40,25),(-6,28),(-11,4)],2.6,r)
    top=lambda u: 46+1.2*u if u<14 else (108+.35*(u-14) if u<50 else (134 if u<92 else (134-1.1*(u-92) if u<118 else (92 if u<136 else 60-.8*(u-136)))))
    big=dict(c=76,w=54,v0=20,spring=62,sharp=1.02,frame=6)
    rng=np.random.default_rng(5)
    wall(F,(0,0),0,L,146,10.,top,[big,dict(c=142,w=20,v0=2.6,spring=30,sharp=1.1),dict(c=17,w=13,v0=14,spring=36,sharp=1.2)],seed=53,courses=(12,),buttress=((36,13,12,100),(116,13,12,92)))
    # great window: four lights under two arches and a wheel; the upper right has fallen out
    def tr(X,Y,Z):
        U,V=X,Z; d=sd_arch(U,V,76,54,20,62,1.02); lights=None
        for i in range(4): q=sd_arch(U,V,76-20.4+13.6*i,10.4,20,48,1.15); lights=q if lights is None else np.minimum(lights,q)
        for c in(-13.6,13.6): lights=np.minimum(lights,np.hypot(U-76-c,V-64.5)-4.3)
        R=np.hypot(U-76,V-82.5); a=np.arctan2(V-82.5,U-76); wheel=np.maximum(R-11.8,-(R-3.6)); sp=np.abs(((a/(np.pi/4))%1)-.5)*np.pi/4*R; wheel=np.maximum(wheel,1.35-(R*np.pi/8-sp)); wheel=np.minimum(wheel,R-1.9); lights=np.minimum(lights,wheel)
        s=np.maximum(d-1,-lights); s=np.maximum(s,np.abs(Y-5)-2.1-.5*np.clip(1.4-np.abs(lights),0,1)); brk=(U-76)*.8+(V-66)*.55-13+2.2*np.sin(V*.6)+1.6*np.sin(U*.9); return np.maximum(s,brk*.7)
    F.add(tr,(46,0,18),(106,10,122),.3)
    for x in(-3,163):
        F.add(lambda X,Y,Z,x=x:np.maximum(np.maximum(np.abs(X-x),np.abs(Y-5))-8+.35*np.clip(1-np.abs((Z%8.2)-4.1)/.6,0,1)+np.clip((Z-(50 if x<0 else 38))*.8,0,99),-Z-1),(x-11,-8,-1),(x+11,18,70),.3)
    heap(F,(104,20),13,8,r,40,4.8,2.,(1.5,.62)); heap(F,(122,-13),10,5,r,20,3.8,1.6,(1.2,.6)); heap(F,(40,19),9,4,r,14,3.4,2.,(1.3,.6))
    for c,s,a in(((84,-13,4),(17,8,7),(15,7,4)),((64,20,4.4),(9,9,7),(35,12,-8)),((150,18,3.6),(13,7,6),(-30,7,9))): block(F,c,s,a,r)
    F.rough(.3,5); F.rough(.12,1.8); F.fill_under(); return F,170000
