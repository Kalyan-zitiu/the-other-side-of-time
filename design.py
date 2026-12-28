from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache
from model import *
from pathlib import Path
import subprocess,sys
gold='#ECC28B';white='#FFF6E5';soft='#D7CEBF';light='#FFE4B4'
@lru_cache(None)
def font(sz,face):
 f=ImageFont.truetype('C:/Windows/Fonts/'+{'ser':'NotoSerifSC-VF.ttf','en':'times.ttf','italic':'timesi.ttf','mono':'consola.ttf','sans':'msyh.ttc','b':'msyhbd.ttc'}[face],sz*2)
 if face=='ser':f.set_variation_by_axes([575])
 return f
def text(d,x,y,s,sz=36,face='ser',c=white,anchor='lm',sw=0):
 d.text((x*2,y*2),s,font=font(sz,face),fill=c,anchor=anchor,stroke_width=sw,stroke_fill='#151314')
def line(d,x,y,X,Y,c=gold,w=1):
 d.line((x*2,y*2,X*2,Y*2),fill=c,width=2*w)
def pixels(d,m,cx,cy,p,c=gold):
 h,w=m.shape
 for i,j in np.argwhere(m):
  x=cx+(j-w/2)*p;y=cy+(i-h/2)*p
  d.rectangle((round(x*2),round(y*2),round((x+p*.86)*2),round((y+p*.86)*2)),fill=c)
def source(s):
 return s.strip()
code=Path('model.py').read_text(encoding='utf8')
log=subprocess.check_output([sys.executable,'model.py']).decode('ascii',errors='replace').splitlines()[-3:]
cards=[(18,23,'title'),(23.5,27.6,'rule'),(28,36,'goal'),(37,41.7,'grid'),(41.7,50.55,'ray'),(50.55,54.4,'cross'),(56,61.55,'two'),(61.55,65.6,'wrong'),(65.6,70.4,'bad'),(70.4,74,'fix'),(74,77.8,'pass'),(78.7,82.55,'extra'),(85.65,93,'remove'),(93,100.5,'test'),(100.5,103,'answer'),(116,128,'count'),(141,160,'end')]
captions=[
(.32,3.17,'先别眨眼啊，盯住最后那个 6'),(3.42,5.34,'我把镜头转 90°'),(5.45,7.87,'诶，怎么就跨年了？'),(8.12,11.92,'你可能觉得，我偷偷把 6 换成了 7'),(12.2,15.28,'其实啊，这里面每一块小方块'),(15.46,17.88,'从头到尾都没动过'),
(22.95,24.29,'要求就两条'),(24.43,27.46,'方块摆好了，只能动镜头'),(29.65,32.0,'我想在里面藏一颗心'),(31.99,35.22,'从正上方往下看，刚好能看见'),(35.45,36.85,'能做到吗？'),
(41.75,44.88,'想象一下，从正面一个亮着的格子'),(44.9,46.8,'往里穿一根线'),(46.94,50.79,'再从侧面，同样的高度也穿一根'),(50.9,53.34,'两根线交叉的地方'),(53.4,55.75,'正好能放一个方块'),
(56.26,59.17,'把所有交点都填上，再转一圈'),(59.36,60.94,'两个年份都对了'),(61.12,62.78,'可你看上面'),(63,65.86,'诶，那哪儿像一颗心啊？'),(66,69.79,'和画好的轮廓一比，多出来 464 格'),
(83.73,86.15,'每次拿掉一块之前'),(86.15,87.94,'都得先检查三个方向'),(88.12,90.46,'要是有一个地方会空出来'),(90.6,92.83,'那就不能动它'),
(93.15,96.52,'现在，咱们用剩下的方块重新投影'),(96.55,98.03,'一格一格地核对'),(98.15,100.4,'正面、侧面、顶面'),(100.5,102.82,'三张图，差了多少格？'),(103.13,104.7,'零'),
(149.65,151.28,'看起来乱糟糟的'),(151.32,154.69,'可新的一年，已经藏在里面了')]
def plate(k):
 im=Image.new('RGBA',(3840,2160));d=ImageDraw.Draw(im)
 def txt(*a,**kw):text(d,*a,**kw)
 def cap(s):txt(960,87,s,22,'mono',gold,'mm')
 def side(id,title,sub=''):
  txt(146,257,id,24,'mono',gold);line(d,146,296,231,296,gold,2)
  txt(140,394,title,72)
  if sub:txt(145,495,sub,32,'sans',soft)
 def mono(y,s,c=light):txt(147,y,s,28,'mono',c)
 if k=='cold':cap('C O D E X     /     3 D    S T U D Y                                      2 0 2 6   /   2 0 2 7')
 if k=='lock':cap('X   Y   Z      /      坐标锁定'.replace('坐标锁定','FIXED COORDINATES'))
 if k=='title':
  txt(148,249,'B站AI无限竞技场    /    单模型实测',26,'sans',gold)
  line(d,148,301,774,301)
  txt(135,438,'时间的侧面',113)
  txt(144,580,'The Other Side of Time',56,'italic',gold)
  txt(148,742,'Codex    ×    Python    /    OpenGL',27,'mono',soft)
 if k=='rule':cap('01    /    FIXED COORDINATES')
 if k=='goal':
  cap('02    /    TOP VIEW')
  if True:pass
 if k=='grid':txt(960,206,'把两个年份画在格子上',52,'ser',white,'mm')
 if k in ['ray','cross','two','wrong']:
  cap({'ray':'01     /     LINE OF SIGHT','cross':'02     /     INTERSECTION','two':'13,128    VOXELS      /      FIRST PASS','wrong':'TOP VIEW     /     FIRST PASS'}[k])
 if k=='cross':
  pass
 if k=='bad':
  txt(165,476,'+464',122,'en','#FFAD89')
  txt(171,602,'俯视图多出的格子',33,'sans',white)
 if k=='fix':cap('MASK    /    13,128   →   9,637')
 if k=='pass':txt(960,938,'三面吻合，剩下 9,637 块',38,'sans',white,'mm')
 if k=='extra':
  txt(151,364,'再加一道题',36,'ser',soft)
  txt(138,513,'2,027',150,'en',gold)
  txt(148,676,'能不能正好留下这么多块？',37,'ser',white)
 if k=='remove':
  txt(148,376,'删除前，检查三面余量',40,'ser')
  for i,s in enumerate([s for s in code.splitlines() if 'if min(front' in s or 'active[y,x,z]=False' in s or 'if n==2027' in s]):
   txt(148,505+59*i,s[2:],25,'mono',light)
 if k in ['test','answer']:
  txt(145,367,'CODEX    /    PROJECTION TEST',24,'mono',gold)
  txt(145,442,'投影误差    正面 / 侧面 / 顶面',32,'sans')
  for i,s in enumerate(log[:2 if k=='test' else 3]):mono(549+i*65,s,soft if i<2 else gold)
 if k=='reveal':cap('2 , 0 2 7     V O X E L S      /      O N E   T A K E')
 if k=='count':cap('M  I  D  N  I  G  H  T')
 if k=='end':
  txt(960,215,'H  A  P  P  Y      N  E  W      Y  E  A  R',40,'en',light,'mm')
  txt(960,887,'新  年  快  乐',50,'ser',white,'mm')
 return im
def subtitle(s):
 im=Image.new('RGBA',(3840,270));d=ImageDraw.Draw(im)
 text(d,960,67,s,37,'b','#fffdf7','mm',4)
 return im

