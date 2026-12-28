import sys,os
sys.path.insert(0,'libs')
from model import *
from scipy.spatial import cKDTree
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from PIL import ImageFont
rng=np.random.default_rng(243)
def xyz(mask):
 y,x,z=np.where(mask)
 return np.column_stack([x-21,8-y,z-21]).astype('f')
def font(name,size):
 return ImageFont.truetype('C:/Windows/Fonts/'+name,size)
def dots(s,n,h,face='times.ttf',sx=1):
 f=font(face,450)
 l,t,r,b=f.getbbox(s)
 im=Image.new('L',(r-l,b-t))
 ImageDraw.Draw(im).text((-l,-t),s,255,font=f)
 pts=np.argwhere(np.array(im)>140)[:,::-1]
 pts=pts[rng.choice(len(pts),n*6,replace=False)].astype(float)
 pts=(pts-[im.width/2,im.height/2])*np.array([h*sx,-h])/im.height
 # Poisson-like sampling via a farthest candidate pool
 dist=np.ones(len(pts))*1e8
 lst=[]
 for i in range(n):
  j=np.argmax(dist);lst.append(pts[j])
  v=pts-pts[j];dist=np.minimum(dist,v[:,0]**2+v[:,1]**2)
 return np.column_stack([lst,rng.uniform(-.25,.25,n)]).astype('f')
if __name__=='__main__':
 cloud=xyz(V);out={}
 for key,m in [('pair',pair),('ok',ok),('bad',pair&~ok),('final',V),('extra',ok&~V)]:out[key]=xyz(m)
 # approximate minimum displacement via local assignment over groups
 n=len(cloud)
 old=cloud[:,[0,2,1]]*[1,-1,1]
 for i in range(10,0,-1):
  p=dots(str(i),n,26,'georgia.ttf')
  def split(A,B,ids):
   if len(ids)<200:
    j=linear_sum_assignment(cdist(A,B))[1];res[ids]=B[j];return
   d=np.ptp(A[:,:2],axis=0).argmax()
   a=np.argsort(A[:,d]);b=np.argsort(B[:,d]);k=len(ids)//2
   for ix in [slice(0,k),slice(k,None)]:split(A[a[ix]],B[b[ix]],ids[a[ix]])
  res=np.zeros_like(p);split(old,p,np.arange(n));out[str(i)]=res;old=res
 out['greet']=dots('2027',n,14,'times.ttf')
 np.savez('data.npz',**out)
 print('baked')
