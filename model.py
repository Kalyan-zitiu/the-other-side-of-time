import numpy as np
from PIL import Image,ImageDraw
def glyph(c):
 im=Image.new('1',(10,17));d=ImageDraw.Draw(im)
 def poly(p):d.polygon(p,1)
 if c=='0':
  d.rounded_rectangle((0,0,9,16),radius=3,fill=1);d.rounded_rectangle((3,3,6,13),radius=1,fill=0)
 if c=='2':
  poly([(0,5),(0,2),(2,0),(7,0),(9,2),(9,7),(3,13),(3,14),(9,14),(9,16),(0,16),(0,12),(6,6),(6,3),(3,3),(3,5)])
 if c=='6':
  d.rounded_rectangle((0,0,9,16),radius=3,fill=1);d.rectangle((3,3,9,6),0);d.rectangle((7,3,9,4),1);d.rectangle((3,10,6,13),0)
 if c=='7':
  poly([(0,0),(9,0),(9,3),(4,16),(1,16),(6,3),(0,3)])
 return np.array(im)
def year(s):
 m=np.zeros((17,43),bool)
 for i,c in enumerate(s):m[:,i*11:i*11+10]=glyph(c)
 return m
F,S=year('2026'),year('2027')
z,x=np.indices((43,43))
u=(x-21)/18.4;v=(20-z)/18
a=np.abs(x-21)
heart=(a<=np.interp(z,[0,2,5,9,16,21,30,40,42],[12,17,20,21,21,20,14,5,4])) & (a>=np.interp(z,[0,2,6],[7,4,0]))
heart &= F.any(0)[None,:]&S.any(0)[:,None]
pair=F[:,:,None]&S[:,None,:]
ok=pair&heart.T[None,:,:]
def check(a):
 return np.array([(a.any(2)!=F).sum(),(a.any(1)!=S).sum(),(a.any(0)!=heart.T).sum()])
if __name__=='__main__':
 print(F.sum(),S.sum(),heart.sum(),pair.sum(),ok.sum(),check(ok))
 print(np.argwhere(F!=ok.any(2)).T,np.argwhere(S!=ok.any(1)).T,np.argwhere(heart!=ok.any(0).T).T)
 for row in ok.any(0).T:print(''.join('#' if c else ' ' for c in row))


# Thin the feasible volume, removing only voxels with three redundant projections.
def thin():
 rng=np.random.default_rng(2027)
 active=ok.copy()
 front=active.sum(2); side=active.sum(1); top=active.sum(0)
 n=int(active.sum())
 for y,x,z in rng.permutation(np.argwhere(active)):
  if min(front[y,x],side[y,z],top[x,z])>1:
   active[y,x,z]=False
   front[y,x]-=1;side[y,z]-=1;top[x,z]-=1;n-=1
   if n==2027:break
 assert n==2027 and not check(active).any()
 return active
V=thin()
if __name__=='__main__':
 print("Codex | 3D projection test")
 for label,vol in [('two views',pair),('three views',ok),('final',V)]:
  print(label,int(vol.sum()),check(vol).tolist())
 np.savetxt('coordinates.csv',np.argwhere(V)[:,[1,0,2]],fmt='%d',delimiter=',',header='x,row,z',comments='')
