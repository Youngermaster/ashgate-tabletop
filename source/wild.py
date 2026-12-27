"""What belongs to nobody: a statue that woke up, something from the cellars, and the wall that walks."""
import sys; sys.path.insert(0,'gen'); from body import *
def rock(F,c,s,a,r,k=.25,rr=.8):
    R,t,q=F.M[-1]; block(F,R@(V(*c)*q)+t,V(*s)*q,(a[0]+np.degrees(np.arctan2(R[1,0],R[0,0])),a[1],a[2]),r,k,rr)
def gargoyle(h):
    """A waterspout statue, still on its corner stone, working out what its wings are for."""
    F=Fig(40,58,h,440,'pave',ONE,7); r=np.random.default_rng(4)
    with at(F,(0,.6,0),-10):
        F.bx((0,1,5.4),(20,21,12),r=.6); F.put(lambda x,y,z:np.abs(z-10.4)-1.1,(0,1,10),16,mode='emb',dep=.8); F.put(lambda x,y,z:np.abs(z-1)-1.4,(0,1,1),16,mode='emb',dep=.8); F.put(lambda x,y,z:np.maximum(np.minimum(sd_arch(x,z,-4.4,6.4,2.8,6.,1.1),sd_arch(x,z,4.4,6.4,2.8,6.,1.1)),y+5),(0,-9.5,5),10,mode='eng',dep=.8); F.put(lambda x,y,z:np.maximum(np.minimum(sd_arch(y,z,-3.6,6.4,2.8,6.,1.1),sd_arch(y,z,5.4,6.4,2.8,6.,1.1)),6-np.abs(x)),(0,1,5),15,mode='eng',dep=.8)
        with at(F,(0,0,11)):
            F.loft([(-.5,0,5,5.,4.6),(4,0,4.6,5.6,5.),(9,0,2.6,5.2,4.4),(13,0,.6,6.2,4.8),(17,0,-1.4,5.8,4.4),(20,0,-2.6,3.6,3.6)],.6)
            for s in(-1,1):
                F.ell((s*5.6,2.8,5.2),(3.1,5.2,4.8),(s*12,-22,0),k=.6); F.cone((s*7.,-.8,6.4),(s*6.2,1.6,1.4),2.3,1.9,.5); F.bx((s*6.4,-1.6,.8),(4.2,6.6,2.6),(-s*10,0,0),r=.9,k=.4)
                for i in(-1,0,1): F.cone((s*6.6+i*1.4,-4.4,.9),(s*6.8+i*1.7,-6.6,.1),.8,.4,.2)
                F.cone((s*5.8,-1.2,16.2),(s*6.8,-3.2,8.6),2.5,1.8,.5); F.cone((s*6.8,-3.2,8.6),(s*3.,-6.9,1.6),1.8,1.6,.3); F.bx((s*2.9,-7.4,1.),(3.8,3.8,2.6),r=.9,k=.3); F.cone((s*6.8,-3.2,8.6),(s*6.4,-.6,5),1.7,1.6,.4)
                for i in(-1,0,1): F.cone((s*2.9+i*1.2,-8.8,1.),(s*2.9+i*1.35,-10.4,.2),.7,.35,.2)
            # chest and ribs
            for i in range(3): F.put(lambda x,y,z,i=i:np.maximum(np.abs(z-7.5-2.1*i+.25*np.abs(x))-.28,np.maximum(np.abs(x)-3.6,y)),(0,-2,10),7,mode='eng',dep=.4)
            for i in range(6): t=i/5; F.cone((0,6.6-7.6*t+2.2*np.sin(3*t),4.5+13*t),(0,8.6-7.6*t+2.2*np.sin(3*t),6.8+13*t),.95,.3,.2)
            # head
            with at(F,(0,-4.4,21),14,-6):
                F.ell((0,.4,1.4),(3.6,3.9,3.5),k=.5); F.cone((0,1.6,-1.6),(0,.6,.6),3.4,3.,.5); F.loft([(-2.2,0,-2.4,1.5,1.7),(-.6,0,-3.4,2.1,2.4),(1.2,0,-3.2,2.1,2.6),(2.4,0,-2.,1.7,1.6)],.4); F.put(lambda x,y,z:np.maximum(np.abs(z+.35-.1*np.abs(x))-.5,y+1.6),(0,-5,-.3),4.2,mode='eng',dep=1.)
                for s in(-1,1):
                    F.ell((s*1.75,-2.7,2.7),(1.,.9,.75),mode='cut',k=.1); F.ell((s*1.7,-2.35,2.65),(.62,)*3,k=.05); F.cone((s*.5,-3.4,3.3),(s*2.9,-2.,4.3),.62,.6,.2); F.cone((s*1.2,-4.9,-.9),(s*1.25,-5.2,.9),.42,.18,.05)
                    F.horn([(s*2.,.6,4.),(s*3.6,1.6,7.2),(s*3.2,4.,10.2)],1.35,.35); F.loft([(1.,s*3.4,.8,1.,1.4),(3.4,s*4.7,1.2,.7,1.4),(6.6,s*6.1,2.,.3,.35)],.2)
                    F.put(lambda x,y,z,s=s:np.hypot(x-s*.8,z-1.5)-.35,(s*.8,-5.6,1.5),1.2,mode='eng',dep=.5)
            F.chain([(0,8.5,1),(3.,11.6,.4),(8.4,10.4,.2),(10.6,5.4,.3)],(1.7,1.4,1.2,.9),.3); F.cone((10.6,5.4,.3),(11.,1.6,.6),1.6,.3,.1)
    # wings reach the ground, so they print by themselves
        for s in(-1,1):
            with at(F,(s*4.4,6.4,0),s*62,0):
                W=poly([(0,30),(3.4*1,38),(4.6,44.5),(7.,37.),(10.6,33),(12.4,22),(12.6,10),(11.4,-.8),(8.8,3.2),(6.6,-.8),(4.,3.4),(1.8,-.8),(-1.6,-.8),(-1.6,20)] if s>0 else [(-a,b) for a,b in((0,30),(3.4,38),(4.6,44.5),(7.,37.),(10.6,33),(12.4,22),(12.6,10),(11.4,-.8),(8.8,3.2),(6.6,-.8),(4.,3.4),(1.8,-.8),(-1.6,-.8),(-1.6,20))])
                F.plate(W,(0,0,0),1.5,46,k=.3,bow=.012*0)
                for (a,b) in((11.6,0),(6.6,0),(1.6,0)): F.cone((s*6.4,0,37),(s*a,0,b),1.35,.8,.3)
                F.cone((s*.4,0,27),(s*5.2,0,39),1.9,1.5,.4); F.horn([(s*4.8,0,40),(s*4.6,0,43.5),(s*3.4,-.4,46.4)],1.3,.35)
    F.rough(.13,2.2); return F.finish(84000)
def tube(F,P,r0,r1,step,seed=0,plates=True):
    from scipy.interpolate import CubicSpline as C; P=np.array(P,float); t=np.linspace(0,1,len(P)); S=C(t,P); u=np.linspace(0,1,400); Q=S(u); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=int(L[-1]/step); U=np.interp(np.linspace(0,L[-1],n+1),L,u); Q=S(U); T=S(U,1); T/=np.linalg.norm(T,axis=1)[:,None]
    for i in range(n):
        a=i/n; r=r0+(r1-r0)*a; F.cone(Q[i],Q[i+1],r*.9,r*.88,.1); g=V(0,1,0)-T[i]*T[i][1]; g=g/np.linalg.norm(g)*r*.05*(1 if r0>5 else 0); F.cyl(Q[i]+g+T[i]*step*.18,Q[i]+g+T[i]*step*.86,r*.91,r2=r*1.05,bev=.5)
    return Q,T
def cellar_worm(h):
    """It has eaten under the city for so long that it forgot what the sky was."""
    F=Fig(60,66,h,441,'pave',PAIR(16),4); r=np.random.default_rng(6)
    for i in range(26):
        a=i*2.399; q=13.5+r.uniform(-1.5,4.5); sz=r.uniform(6,10); rock(F,(2+q*np.cos(a),5+q*.92*np.sin(a),1.+r.uniform(-.4,2.2)*(1 if q<15 else .3)),(sz,sz*.8,4.),(np.degrees(a),-r.uniform(16,38),r.uniform(-8,8)),r)
    F.loft([(-1,2,5,16,15),(1.5,2,5,14,13),(4,2,5,10.5,10)],.6)
    Q,T=tube(F,[(3,9,-1),(7,10,14),(6.4,5,29),(0,-2.4,40),(-6,-9.4,48.6)],10.2,7.6,4.4)
    for q,t in zip(Q[1:-1],T[1:-1]):              # a ridge of worn plates down the back
        b=V(0,1,0)-t*t[1]; b/=np.linalg.norm(b); F.cone(q+b*8.6,q+b*11.6+t*3.2,2.1,.5,.2)
        for s in(-1,1): e=np.cross(t,b)*s; w=(e*.8+b*.55); w/=np.linalg.norm(w); F.cone(q+w*8.4,q+w*10.4+t*2.4,1.5,.45,.2)
    d=T[-1]; e=Q[-1]; yaw=np.degrees(np.arctan2(d[0],-d[1])); pt=-np.degrees(np.arccos(d[2]))
    # mouth: local z runs along the worm
    M=np.stack([np.cross([0,0,1.],d)/np.linalg.norm(np.cross([0,0,1.],d)),np.zeros(3),d]); M[1]=np.cross(M[2],M[0]); Rk=M.T; Rw,t0,k0=F.M[-1]; F.M.append((Rw@Rk,Rw@e+t0,k0))
    F.loft([(-3,0,0,7.4,7.4),(1,0,0,8.6,8.6),(4.6,0,0,9.8,9.8),(6.4,0,0,9.,9.)],.2); F.loft([(-3.4,0,0,1.2,1.2),(0,0,0,4.2,4.2),(6.6,0,0,8.,8.)],.1,mode='cut')
    for i in range(4): a=i*np.pi/2+np.pi/4; c,s=np.cos(a),np.sin(a); F.horn([(c*8.6,s*8.6,3.4),(c*11.4,s*11.4,8.4),(c*9.2,s*9.2,13.6)],2.5,.5,.4)
    for j,(q,z,n) in enumerate(((7.2,5.2,14),(5.6,2.,11))):
        for i in range(n): a=2*np.pi*(i+.5*j)/n; c,s=np.cos(a),np.sin(a); F.cone((c*q,s*q,z),(c*(q-2.3),s*(q-2.3),z+1.3),.85,.25,.05)
    F.M.pop()
    for P in([(-15,-2,-1),(-17,-4,7),(-15.4,-8.4,13.4)],[(-9,14,-1),(-13,17,8),(-14.,14.6,15.4)],[(16,-7,-1),(19.4,-9,6),(18.,-13.,11.4)]):    # its young
        Q,T=tube(F,P,2.9,2.1,2.); F.ell(Q[-1],(2.4,2.4,2.4),k=.2); g=Q[-1]+T[-1]*1.9; F.ell(g,(1.45,)*3,mode='cut',k=.1)
        for i in range(5): u=np.cross(T[-1],[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(T[-1],u); a=i*1.2566; F.cone(Q[-1]+(u*np.cos(a)+v*np.sin(a))*1.8+T[-1]*1.,Q[-1]+(u*np.cos(a)+v*np.sin(a))*1.7+T[-1]*3.,.6,.25,.05)
    F.rough(.12,2.); return F.finish(112000)
def wallwalker(h):
    """A piece of the cathedral that got up to defend itself. The window in its chest still glows."""
    F=Fig(60,82,h,442,'pave',PAIR(16),4); r=np.random.default_rng(12); B=lambda c,s,a=(0,0,0):rock(F,c,s,a,r,.2,.9)
    with at(F,(0,3,0)):
        for s in(-1,1):
            B((s*10.6,-2.4,3.6),(12.4,17,8.6),(-s*8,0,0)); B((s*10.8,.6,11.4),(10.6,11.6,8.4),(s*6,3,0)); B((s*10.2,.4,18.4),(9.4,10.4,7.),(-s*5,-3,0)); B((s*9.6,.4,25.4),(11.4,12.4,8.),(s*4,0,0)); F.cone((s*10,0,4),(s*9.6,0,26),4.6,4.6,.1)
        hip=lambda x,y,z:np.maximum(np.maximum(np.maximum(np.abs(x)-10.-np.clip(z-24,0,5.4)*1.,np.abs(y-.4)-5.8-np.clip(z-26,0,2.4)),np.maximum(13-z,z-31)),-sd_arch(x,z,0,10.,-9,14.5,1.05)); F.put(hip,(0,0,22),20)      # a doorway between the legs
        # torso: a length of wall with a pointed gable
        def wall_(x,y,z): return np.maximum(np.maximum(np.abs(x)-16.2-.04*(z-30),np.abs(y-.4)-8.6),np.maximum(29.-z,(z-58+np.abs(x)*1.0-6.)*.7))
        F.put(wall_,(0,0,47),30)
        def joints(x,y,z): q=z-30; n=np.floor(q/4.6); sh=(n%2)*4.3; u=np.where(np.abs(y-.4)>8.,x,y); return np.minimum(np.abs((q%4.6)-0)*1.,np.where(True,np.abs(((u+sh+100)%8.6)-4.3)*1.,9))-.36
        F.put(joints,(0,0,45),28,mode='eng',dep=.65)
        d=lambda x,z:sd_arch(x,z,0,15.,33.5,45.5,1.08); F.put(lambda x,y,z:np.maximum(np.maximum(d(x,z)-2.4,y+6.5),-9-y*0-99),(0,-8.4,45),16,mode='emb',dep=1.1)
        F.put(lambda x,y,z:np.maximum(d(x,z),np.maximum(y+5.2,-12-y)),(0,-8.4,45),15,mode='cut')
        def tr(x,y,z): l=np.minimum(np.minimum(sd_arch(x,z,-3.65,6.1,33.5,43,1.12),sd_arch(x,z,3.65,6.1,33.5,43,1.12)),np.hypot(x,z-51.6)-2.7); return np.maximum(np.maximum(d(x,z)-.5,-l),np.abs(y+7.1)-1.25)
        F.put(tr,(0,-7.1,45),15,k=.1); F.put(lambda x,y,z:np.maximum(np.abs(((x*.707+(z-40)*.707+50)%3.2)-1.6)*-1+1.35,np.maximum(d(x,z),-99)),(0,-5.4,45),13,mode='emb',dep=.0)
        # head: the keystone face over the window
        F.loft([(53,0,-7.4,2.2,2.),(57,0,-9.2,4.6,3.8),(62.5,0,-8.6,4.8,4.4),(65,0,-8,3.8,3.6),(70,0,-7,.9,.9)],.2,'square',lin=True); F.put(lambda x,y,z:np.maximum(np.minimum(sd_arch(x,z,-2.,2.2,58.6,60.6,1.1),sd_arch(x,z,2.,2.2,58.6,60.6,1.1)),y+9),(0,-12.4,60),4.4,mode='eng',dep=1.2); F.put(lambda x,y,z:np.maximum(np.maximum(np.abs(z-56.4-.0*x)-.45,np.abs(x)-1.9),y+8),(0,-12,56.4),3,mode='eng',dep=.8); F.put(lambda x,y,z:np.abs(z-63.2)-.7,(0,-8.6,63),7,mode='emb',dep=.6)
        for s in(-1,1):
            # shoulder: a buttress top with a pinnacle
            F.loft([(42,s*17.,.4,2.4,4.),(49,s*20.,.4,7.6,8.),(56.5,s*20.4,.4,8.4,8.6),(58,s*20.4,.4,7.6,7.8)],.1,'square',lin=True); F.put(lambda x,y,z:np.abs(z-55.6)-.9,(s*20,.4,55.6),13,mode='emb',dep=.8); F.put(lambda x,y,z,s=s:np.maximum(sd_arch(x,z,s*21.,6.,47.5,50.6,1.1),y+4),(s*21,-8.4,51),6,mode='eng',dep=.8)
            H=76 if s>0 else 66; F.loft([(57,s*21.,.4,4.4,4.4),(61,s*21.,.4,3.6,3.6),(62,s*21.,.4,4.,4.)]+([(H,s*21.,.4,.6,.6)] if s>0 else [(H,s*21.6,.4,2.7,2.7)]),.1,'square',lin=True)
            # arm: column drums, and a fist of the corner stone, planted on the ground
            P=[(s*20.4,.0,46),(s*22.4,-2.,37.5),(s*22.6,-5.,28.5),(s*22.,-8.6,19.5),(s*21.4,-10.4,12)]
            for i in range(4): a,b=V(*P[i]),V(*P[i+1]); F.cyl(a+(b-a)*.04,b-(b-a)*.04,(4.9,4.7,5.2,5.6)[i],bev=.7); F.cone(a,b,3.9,4.2,.05)
            for i in(1,2):
                a,b=V(*P[i]),V(*P[i+1])
                def fl(x,y,z): t=(z-a[2])/(b[2]-a[2]); u,w=x-a[0]-t*(b[0]-a[0]),y-a[1]-t*(b[1]-a[1]); return np.maximum(np.abs(((np.arctan2(w,u)*5/np.pi)%1)-.5)*np.hypot(u,w)*.628-.42,np.abs(t-.5)-.36)
                F.put(fl,(a+b)/2,7,mode='eng',dep=.6)
            B((s*21.2,-11.4,6.4),(12.6,13,14),(s*6,0,0))
            for i in(-1,0,1): F.put(lambda x,y,z,i=i,s=s:np.maximum(np.maximum(np.abs(x-s*21.2-3.2*i)-.4,y+14),np.maximum(z-10.6,.8-z)),(s*21.2,-17.6,6),7,mode='eng',dep=.9)
        F.ell((12.6,-6,58.4),(3.4,2.6,1.4),k=.4); F.ell((-6,6,64),(4,3,1.3),k=.4)
    k=len(F.M); G=[(0,-19,2.8,5),(14,18,2.4,4),(-16,17,2.8,5),(-4,21,1.8,4)]
    for x,y,z,s in G: chunk(F,(x,y,z+TOP-1.6),s,r)
    F.rough(.16,3.); F.rough(.07,1.5); return F.finish(135000)
