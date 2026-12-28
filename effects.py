import numpy as np
from math import pi
rng=np.random.default_rng(111)
stars=rng.random((1450,7)).astype('f')
bursts=[]
for i,(t,x,y,s) in enumerate([(128,0,.06,.41),(128.65,-.56,.09,.31),(129.3,.52,.19,.35),(130.4,-.24,.19,.46),(131.4,.33,.02,.41),(132.1,-.71,.23,.31),(132.65,.63,.11,.36),(133.4,-.09,.14,.53),(134.75,-.54,-.03,.39),(135.35,.51,.19,.36),(136.25,.05,.13,.51),(138,-.69,.18,.29),(138.6,.66,.12,.32),(141,-.52,.21,.23),(141.4,.59,.19,.27),(146,-.68,.14,.22),(148.4,.72,.23,.25),(153.1,-.7,.23,.225),(153.7,.7,.21,.23)]):
 n=365 if s>.32 else 200
 v=rng.normal(size=(n,3));v/=np.linalg.norm(v,axis=1)[:,None];v=v[:,:2]*rng.uniform(.74,1.07,(n,1))*s
 life=rng.uniform(1.4,3.7,(n,1))
 colors=[[1,.54,.12],[1,.17,.045],[.53,.7,1],[1,.77,.36],[1,.28,.14]]
 c=np.tile(colors[i%5],(n,1));c[::4]=[1,.8,.48]
 bursts.append((t,np.array([x,y]),v.astype('f'),life.astype('f'),c.astype('f')))
def dust(t):
 p=stars.copy();p[:,0]=(p[:,0]-.5)*2+.036*np.cos(p[:,1]*12+t*.24)
 p[:,1]=(p[:,1]+t*(.003+.006*p[:,2]))%1-.5
 p[:,2]=2.1+8*p[:,2]**6;p[:,3:6]=[1,.61,.31]
 p[:,6]=(.1+stars[:,6]**6*1.6)*(.6+.39*np.sin(t*1.7+stars[:,4]*48))
 if 30<t<37:
  # trace a moving rose-gold heart
  j=np.arange(1150,dtype='f');u=j*.005464
  k=np.clip((t-30)/3.5-j*.00066,0,1); k=k*k*(3-2*k)
  pos=np.empty((len(j),7),'f')
  pos[:,0]=.31*np.sin(u)**3+np.sin(j*7.11+t)*(1-k)*.87
  pos[:,1]=.018*(13*np.cos(u)-5*np.cos(2*u)-2*np.cos(3*u)-np.cos(4*u))+np.cos(j*.344-t)*(1-k)*.72+.04
  pos[:,2]=10+5*np.cos(u*4+t*3);pos[:,3:6]=[1,.22,.11];pos[:,6]=k*1.7*min(1,(37-t)*1.6)
  return np.concatenate([p,pos])
 if t<127:return p
 result=[p]
 for s,org,v,life,c in bursts:
  d=t-s
  if not 0<d<3.8:continue
  lag=np.linspace(0,min(.55,d),20,dtype='f')[None,:]
  q=d-lag
  g=(1-np.exp(-1.57*q))
  pts=np.empty((len(v),20,7),'f')
  pts[:,:,0]=org[0]+g*v[:,0:1]
  pts[:,:,1]=org[1]+g*v[:,1:2]-.043*q*q
  pts[:,:,2]=4.3+6*np.exp(-lag*18)+4*np.exp(-4*d)
  pts[:,:,3:6]=c[:,None,:]
  pts[:,:,6]=(np.clip(1-d/life,0,1)**1.55)*(2+np.cos(32*life+d*18))*(.03+2.55*np.exp(-lag*7))
  result.extend([pts.reshape(-1,7),np.array([[*org,370,1,.63,.31,6*np.exp(-8*d)]],'f')])
 return np.concatenate(result)

