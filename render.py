import os,sys,time,subprocess,threading,queue
import moderngl as gl, numpy as np
from PIL import Image
import imageio_ffmpeg as ff
from staging import *
from effects import dust
from design import *
from pathlib import Path
size=int(os.getenv('SIZE','1080'));w,h=size*16//9,size
ctx=gl.create_standalone_context(require=430)
def buf(w,h,depth=False,dtype='f2'):
 tex=ctx.texture((w,h),4,dtype=dtype);tex.repeat_x=tex.repeat_y=False
 return ctx.framebuffer([tex],ctx.depth_renderbuffer((w,h)) if depth else None)
sceneF=buf(w,h,True);small=buf(w//4,h//4);middle=buf(w//4,h//4);far=buf(w//12,h//12);tmp=buf(w//12,h//12)
out=buf(w,h,False,'f1')
def tex(f):return f.color_attachments[0]
def load(s):return Path(s+'.glsl').read_text().split('---')
vs,bg,blur,final,spt,fpt=load('screen')
def pr(v,f):return ctx.program(vertex_shader=v,fragment_shader=f)
def params(p,**args):
 for k,v in args.items():p[k].value=v
def quad(f):
 p=pr(vs,f);vao=ctx.vertex_array(p,[])
 def draw(dst,*texs,**kwargs):
  dst.use()
  for i,(name,src) in enumerate(texs):src.use(i);p[name]=i
  params(p,**kwargs);vao.render(vertices=3)
 return draw
base,bl,post=[quad(f) for f in (bg,blur,final)]
cp=pr(*load('cube'))
cube=[]
for a in range(3):
 for d in [-1,1]:
  for x,y in [(-1,-1),(1,-1),(1,1),(1,1),(-1,1),(-1,-1)]:cube.append(np.roll([x*d,y,d],a))
inst=ctx.buffer(reserve=24000*24)
cvao=ctx.vertex_array(cp,[(ctx.buffer(np.array(cube,'f')), '3f','pos'),(inst,'3f 3f/i','P','meta')])
pp=pr(spt,fpt);pts=ctx.buffer(reserve=4000000);pvao=ctx.vertex_array(pp,[(pts,'3f 4f','a','b')])
art=ctx.texture((3840,2160),4);sub=ctx.texture((3840,270),4)
old=[None,None]
def draw_text(j,t,arr,build,dest):
 for start,end,k in arr:
  if start<=t<end:
   if k!=old[j]:
    dest.write(build(k).tobytes());old[j]=k
   return min(sm(start,start+(.38 if not j else .09),t),1-sm(end-(.26 if not j else .06),end,t))
 return 0.
def frame(t):
 m,M,span,center,red,clock,rad,flash=scene(t)
 ta=draw_text(0,t,cards,plate,art);sa=draw_text(1,t,captions,subtitle,sub)
 if 85.65<=t<93:
  count=int(np.sum(m[:,3]>.001))
  meter=Image.new("RGBA",(1330,190));dm=ImageDraw.Draw(meter)
  text(dm,10,46,f"{count:,}   /   9,637",39,"mono",gold)
  art.write(meter.tobytes(),viewport=(275,368,1330,190))
  
 sceneF.use();sceneF.clear();base(sceneF,t=t,clockA=clock,center=center,rad=rad,red=red,flash=flash)
 ctx.enable(gl.BLEND|gl.PROGRAM_POINT_SIZE);ctx.blend_func=(gl.ONE,gl.ONE)
 p=dust(t);pts.write(p);pp['scale']=size/1080;pvao.render(gl.POINTS,vertices=len(p));ctx.disable(gl.BLEND)
 ctx.enable(gl.DEPTH_TEST|gl.CULL_FACE)
 cp['cam'].write(M.T.copy());params(cp,offset=center,span=span,t=t,rose=red)
 if len(m):inst.write(m);cvao.render(instances=len(m))
 ctx.disable(gl.DEPTH_TEST|gl.CULL_FACE)
 bl(middle,('src',tex(sceneF)),stepv=(5/w,0));bl(small,('src',tex(middle)),stepv=(0,5/h))
 bl(tmp,('src',tex(small)),stepv=(18/w,0));bl(far,('src',tex(tmp)),stepv=(0,18/h))
 fade=sm(0,.34,t)*(1-sm(158.1,160,t))
 post(out,('src',tex(sceneF)),('halo',tex(small)),('haze',tex(far)),('art',art),('subs',sub),ta=ta,sa=sa,fade=fade,grain=t*.011,drift=(1-ta)*.012)
def shot(t):
 frame(t)
 im=Image.frombytes('RGBA',(w,h),out.read(components=4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).convert('RGB')
 return im
if __name__=='__main__' and sys.argv[1]=='test':
 times=list(map(float,sys.argv[2:]))
 board=Image.new('RGB',(1440,270*((len(times)+2)//3)))
 for i,t in enumerate(times):
  im=shot(t);im.save('p%g.jpg'%t,quality=94);board.paste(im.resize((480,270)),(i%3*480,i//3*270))
 board.save('board.jpg',quality=93)


def movie(start,end,target):
 pack=quad(Path("pack.glsl").read_text())
 dst=buf(w//4,h*3//2,False,'f1')
 pool=[ctx.buffer(reserve=w*h*3//2) for _ in range(3)]
 cmd=[ff.get_ffmpeg_exe(),'-y','-loglevel','warning','-f','rawvideo','-pix_fmt','nv12','-s',f'{w}x{h}','-r','60','-i','pipe:0','-an','-c:v','h264_nvenc','-preset','p5','-tune','hq','-rc','vbr','-cq','16','-b:v','55M','-maxrate','110M','-bufsize','180M','-g','120','-bf','3','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',target]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 q=queue.Queue(maxsize=6)
 def send():
  while True:
   data=q.get()
   if data is None:break
   proc.stdin.write(data)
  proc.stdin.close()
 worker=threading.Thread(target=send,daemon=True);worker.start();starttime=time.perf_counter()
 for i in range(end-start+2):
  if i<end-start:
   frame((start+i)/60);pack(dst,('src',tex(out)));dst.read_into(pool[i%3],components=4)
  if i>=2:
   if proc.poll()!=None:raise RuntimeError('encoder')
   q.put(pool[(i-2)%3].read())
  if i%300==0:print(i+start,round(time.perf_counter()-starttime,1),flush=True)
 q.put(None);worker.join();assert proc.wait()==0
 print('done',round(time.perf_counter()-starttime,2),flush=True)
if __name__=='__main__' and sys.argv[1]=='film':
 movie(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4])
