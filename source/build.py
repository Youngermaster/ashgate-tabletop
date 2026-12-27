import sys,time,importlib; sys.path.insert(0,'gen'); import stone,trimesh,numpy as np
def run(names,h=.42):
    for mod,n in names:
        t=time.time(); F,k=getattr(importlib.import_module(mod),n)(h); m=F.mesh(k); m.export(f'out/{n}.stl'); oh,big=stone.overhang(m); e=(m.bounds[1]-m.bounds[0]).round(1).tolist(); print(f'{n:14s} {e} {m.volume/1000:6.1f} cm3 tight={m.is_watertight} tol={F.tol:.3f} {len(m.faces)//1000}k overhang={oh:.0f}mm2 {big[:5]} {time.time()-t:.0f}s',flush=True)
if __name__=='__main__': run([a.split('.') for a in sys.argv[1:]])
