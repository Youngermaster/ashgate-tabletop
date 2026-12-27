import sys; sys.path.insert(0,'gen'); from view import *; from PIL import Image
def sheet(rows,out,size=(1000,800)):
    ims=[]
    for i,(its,frm) in enumerate(rows): shot(its,f'pic/_{i}.png',frm,size=size); ims.append(Image.open(f'pic/_{i}.png').convert('RGB'))
    n=len(ims); c=2 if n>1 else 1; r=-(-n//c); W=Image.new('RGB',(size[0]*c,size[1]*r))
    for i,m in enumerate(ims): W.paste(m,((i%c)*size[0],(i//c)*size[1]))
    W.save(out)
def L(n,dz=0,d=(0,0)): m=trimesh.load(f'out/{n}.stl'); m.apply_translation([*d,dz]); return m
