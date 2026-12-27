import sys; sys.path.insert(0,'gen'); from board import *; from PIL import ImageDraw,ImageFont
F1=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30); F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
RED,BLUE='#a4523a','#3f6d7a'
def label(path,items):
    im=Image.open(path).convert('RGB'); d=ImageDraw.Draw(im)
    for x,y,t,f in items: d.text((x,y),t,font=f,fill='#2b2a27',anchor='ma')
    im.save(path)
def scene():
    q=pieces(); I=[(m,P[k][3]) for k,m in q.items()]+[(at(L(f,60.02),P[r]),W) for f,r in FLOOR.items()]+[(at(veil(),P['gate']),'#ff9a2e')]
    b=trimesh.creation.box((600,400,4)); b.apply_translation([300,200,-2.05]); I.append((b,'#837a6d',1))
    for x,y,z,bs,h in((300,258,0,40,46),(262,228,0,32,34),(330,226,0,32,34),(362,196,0,32,34),(66,72,64,32,34),(74,142,0,32,34),(118,100,0,40,42),(515,62,64,32,34),(520,142,0,40,42),(476,160,0,32,34),(300,140,0,60,62),(190,74,0,32,34),(150,268,0,32,34),(452,36,0,32,34)): I+=figure(x,y,z,bs,h,c=RED if x<310 else BLUE)
    return I
if __name__=='__main__':
    I=scene(); shot(I,'pic/board.png',(-20,34),at=(300,195,30),span=520,size=(1800,1250)); shot(I,'pic/layout.png',(0,89.5),at=(300,200,0),span=500,size=(1600,1130),floor='#d8d4cb')
    q=pieces(); shot([(L('gate'),K),(veil(),'#ff9a2e')]+figure(0,-9,11.7,32,36,c=RED)+figure(-34,-66,0,40,44,c=BLUE)+figure(48,-66,0,32,34,c=BLUE),'pic/gate.png',(-22,15),at=(0,-8,62),span=205,size=(1500,1150))
    shot([(L('ruin_a'),S),(L('floor_a',60.02),W)]+figure(44,36,64,32,34,c=RED)+figure(80,60,2.6,40,42,c=BLUE)+[(L('ruin_b',d=(290,0)),S),(L('floor_b',92,d=(290,0)),W)],'pic/ruins.png',(180-0,30),at=(142,45,48),span=232,size=(1900,1150))
    shot([(L('facade'),S)]+figure(60,-46,0,32,34,c=RED)+figure(118,40,0,40,42,c=BLUE),'pic/cathedral.png',(-26,13),at=(82,0,60),span=205,size=(1500,1100))
    C=[('barricade_a',0,0),('barricade_b',110,0),('fallen_column',222,0),('supplies',330,0),('lamp',398,0),('rubble',0,-92),('crater',98,-92),('bell',196,-92),('shards',290,-92)]
    shot([(center0(L(n),x,y),K if n=='shards' else('#8b7a4f' if n=='bell' else S)) for n,x,y in C]+figure(372,-92,0,32,34,c=RED),'pic/cover.png',(0,36),at=(190,-46,14),span=262,size=(1900,1050)) 
    B=['base_32_paving_a','base_32_paving_b','base_32_tomb_a','base_32_tomb_b','base_40_paving','base_40_tomb','base_60_paving','base_60_tomb']; X=[0,38,76,114,156,202,258,322]; f=L('magnet_foot_40'); f.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0])); g=L('base_40_paving'); g.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
    shot([(center0(L(n),x,0),S if 'pav' in n else '#6f747b') for n,x in zip(B,X)]+[(center0(g,120,-62),S),(center0(f,190,-62),W)],'pic/bases.png',(0,48),at=(161,-22,0),span=212,size=(1900,1000))
    im=Image.open('pic/layout.png').convert('RGB'); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24); k=1130/500
    for n,t,dx,dy in(('gate','The Gate',0,62),('ruin_a','Corner ruin A',62,-22),('ruin_b','Corner ruin B',-52,-18),('facade','Cathedral front',30,20),('shards','Shards',0,-34),('barricade_a','Barricade A',0,-26),('barricade_b','Barricade B',0,-26),('fallen_column','Fallen column',-8,66),('rubble','Rubble',0,-40),('supplies','Supplies',0,-32),('crater','Crater',0,-50),('bell','Fallen bell',0,-42),('lamp','Shrine lamp',0,-28),('lamp2','Shrine lamp',0,-28)):
        x,y=P[n][0]+dx,P[n][1]+dy; X,Y=800+(x-300)*k,565-(y-200)*k; w=d.textlength(t,font=f)/2+8; d.rounded_rectangle((X-w,Y-16,X+w,Y+16),8,fill='#f4f1ea'); d.text((X,Y),t,font=f,fill='#2b2a27',anchor='mm')
    im.save('pic/layout.png')
