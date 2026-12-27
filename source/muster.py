"""Builds every figure at full detail: python3 gen/muster.py [name ...]"""
import sys,importlib,time; sys.path.insert(0,'gen'); import stone,body,numpy as np
ALL={'buried':dict(sleeper_a=.15,sleeper_b=.15,doorward=.17,locksmith=.2),'oath':dict(watch_a=.14,watch_b=.14,bellringer=.16,pilgrim_engine=.2),'scrap':dict(scav_a=.14,scav_b=.14,boss=.17,hauler=.2),'wild':dict(gargoyle=.16,cellar_worm=.2,wallwalker=.21)}
if __name__=='__main__':
    for mod,D in ALL.items():
        for n,h in D.items():
            if len(sys.argv)>1 and n not in sys.argv[1:]: continue
            t=time.time(); F,k=getattr(importlib.import_module(mod),n)(h); I=[i for i in body.islands(F) if i[0]>.25]; m=F.mesh(k); m.export(f'out/{n}.stl'); oh,big=stone.overhang(m,30)
            print(f'{n:14s} {(m.bounds[1]-m.bounds[0]).round(1).tolist()} {m.volume/1000:.1f} cm3 tight={m.is_watertight} bodies={m.body_count} {len(m.faces)//1000}k tol={F.tol:.3f} over={oh:.0f} {big[:4]} islands={sorted(I,key=lambda q:-q[0])[:5]} {time.time()-t:.0f}s'.replace('np.float64',''),flush=True)
