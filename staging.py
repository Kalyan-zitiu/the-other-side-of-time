import numpy as np
from math import sin,cos,pi
from model import F,S,check,V,pair,ok,heart
D=dict(np.load("data.npz"))
P=D['final']
rng=np.random.default_rng(27)
noise=rng.normal(size=(2027,3)).astype('f')
burst=noise/np.linalg.norm(noise,axis=1)[:,None]*rng.uniform(19,61,(2027,1))
def sm(a,b,t):
 k=np.clip((t-a)/(b-a),0,1);return k*k*(3-2*k)
def ramp(t,*ks):
 for (a,x),(b,y) in zip(ks,ks[1:]):
  if t<b:return x+(y-x)*sm(a,b,t)
 return ks[-1][1]
def cam(a,b):
 a,b=np.radians([a,b])
 return np.array([[cos(a),0,sin(a)],[sin(a)*sin(b),cos(b),-cos(a)*sin(b)],[-sin(a)*cos(b),sin(b),cos(a)*cos(b)]],'f')
def boxes(p,w=.92,id=0,col=0):
 data=np.empty((len(p),6),'f');data[:,:3]=p;data[:,3]=w;data[:,4]=(np.arange(len(p))*0.618034+id)%1;data[:,5]=col;return data
def scene(t):
 a,b,h,x,y,red,clock,rad,flash=0,0,36,0,.012,0,.35,.462,0
 m=boxes(P)
 if t<12:
  a=90*sm(3.36,5.84,t);b=sin(a*pi/90)*9
  h=ramp(t,(0,33),(3.3,30),(4.6,39),(6,31),(8.4,34),(12,30))

 elif t<37:
  a=90-153*sm(12,35,t);b=27*sm(12,20,t)-49*sm(20,31,t)
  h=ramp(t,(12,30),(17,60),(20,76),(23,50),(26,14),(29,36),(34,74),(37,69))
  x=.37*sm(16.8,19.7,t)*(1-sm(21.6,24.6,t));clock=.78;rad=.398
  # A film-title orbit, then glide close to the material.
  if t>=30:
   k=sm(30,37,t);m=boxes(P+noise*k*k*33,.92*(1-k*k))
   clock*=1-k
 elif t<56.4:

  # A pair of projection grids and intersecting sight lines.
  a=45+8*sin((t-40)*.37);b=20+10*sm(42,55,t);h=47-14*sm(47,56,t);clock=0
  rows,xx=np.where(F);rr,zz=np.where(S)
  L=np.column_stack([xx-21,8-rows,xx*0-23]);R=np.column_stack([zz*0+23,8-rr,zz-21])
  # Project two grids from behind the model.

  # pick real pixels near the centre
  ty=0;tx=-8;tz=7;assert F[8,tx+21] and S[8,tz+21]
  q=np.linspace(-23,tz,150);u=np.linspace(23,tx,200)
  l=np.column_stack([q*0+tx,q*0+ty,q]);r=np.column_stack([u,u*0+ty,u*0+tz])
  m=np.concatenate([boxes(L,.78,0,-.75),boxes(R,.78,0,-.55),boxes(l[:int(150*sm(43.1,46.1,t))],.27,0,-4.3),boxes(r[:int(200*sm(47,50.3,t))],.27,0,-4.3),boxes(np.array([[tx,ty,tz]]),2.6*sm(50.5,51.4,t),.1,1)])
  # shift the construction so the intersection stays in the frame
  x=0;y=-.055-.027*sm(42,53,t)
  h=56-3*sm(49,55,t)
  if t<42:
   k=sm(37,42,t)
   L2=np.column_stack([xx-45,8-rows,xx*0]);R2=np.column_stack([zz+3,8-rr,zz*0])
   B=np.vstack([L2,R2]);A=np.vstack([L,R])@cam(a,b).T
   m=boxes(B*(1-k)+A*k,.85*sm(37,38.2,t))
   a=b=0;y=-k*.055
  if t>54:
   k=sm(54,56.4,t);m[:,3]*=1-k
   m=np.concatenate([m,boxes(D['pair'],.86*sm(0,.65,k*1.46-(D['pair'][:,1]+8)*.05))])
   a*=1-k;b*=1-k;h=53-18*k;y=-.082+.094*k
  
 elif t<74:
  a=90*sm(57.6,59.55,t)*(1-sm(61.7,63.6,t));b=90*sm(61.3,63.75,t)
  h=35+26*sm(60.6,63.8,t);x=.279*sm(63.5,66.3,t)*(1-sm(70,74,t))
  clock=.35;rad=.421
  m=np.concatenate([boxes(D['ok'],.88),boxes(D['bad'],.88*(1-sm(0,.42,(t-70)*.4-(D['bad'][:,2]+21)*.024)),0,sm(65,66.6,t))])
  red=.68*sm(72,74,t)
 elif t<93:
  a=154*sm(75,94,t);b=90-107*sm(74.8,88,t)+31*sm(88,93,t)
  x=.34*sm(77,80,t)*(1-sm(81,84,t))+.32*sm(85,88,t);y=.012;h=ramp(t,(74,61),(79,73),(83,69),(85,45),(89,77),(93,71));rad=.407
  red=.68*(1-sm(74,78,t))
  extra=D['extra'];tag=(extra[:,1]+8)*.048+((np.arange(len(extra))*.618)%1)*.23
  scale=1-sm(0,.11,(t-83)/8-tag)
  m=np.concatenate([m,boxes(extra,.92*scale,0,4*scale*(1-scale))])
 elif t<105:
  h=62;x=.32*(1-sm(102,105,t));rad=.371
  a=ramp(t,(93,153),(97.65,0),(98.25,0),(99,90),(99.37,90),(100.32,0))
  b=ramp(t,(93,14),(97,0),(99.35,0),(100.2,90),(102.3,90),(105,0))
  h=ramp(t,(93,71),(97.6,47),(99.35,47),(100.2,64),(102.3,64),(105,34))
  red=.76*sm(99.6,100.5,t)*(1-sm(102.3,105,t))
 elif t<116:
  a=90*sm(107.6,110.1,t)*(1-sm(111.5,114.3,t));b=90*sm(111.45,114.35,t)
  h=ramp(t,(105,34),(107.5,31),(108.8,39),(110,32),(111.3,32),(114,57),(116,58))
  red=.84*sm(112,114.65,t);clock=.64;rad=.452
 elif t<128:
  clock=1;rad=.402;h=40;y=0
  if t<118:
   k=sm(116,118,t);fromp=P[:,[0,2,1]]*[1,-1,1]
   p=fromp*(1-k)+D['10']*k+noise*4*sin(pi*k);red=.84*(1-k)
   h=58-18*k;w=.92-.5*k
  else:
   i=10-int(t-118);s=t-int(t);k=sm(.54,.99,s) if i>1 else 0.
   p=D[str(i)]*(1-k)+D[str(max(i-1,1))]*k+noise*.65*sin(pi*k)
   w=.43;flash=.055*np.exp(-7*s)
  m=boxes(p,w,0,-1.8)
 else:
  h=40;y=0;clock=.3*(1-sm(128,130,t))+.5*sm(140,145,t);rad=.46
  fx=sm(128,130.7,t);back=sm(136,142,t)
  p=(1-back)*(D['1']+burst*(1-np.exp(-1.35*(t-128)))-np.array([0,.59*(t-128)**2,0]))+back*D['greet']+noise*(4*sin(back*pi))
  m=boxes(p,.43-.20*fx+.18*back,0,-1.82)
  flash=2.9*np.exp(-5*(t-128))
  h+=2*sm(142,160,t);y=-.018*back
 return m,cam(a,b),h,(x,y),red,clock,rad,flash


