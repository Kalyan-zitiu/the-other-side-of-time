#version 330
in vec3 pos;in vec3 P;in vec3 meta;
out vec3 local,world;flat out vec3 prm;
uniform mat3 cam;uniform vec2 offset;uniform float span;
void main(){
 
 local=pos;prm=meta;world=P+pos*meta.x*.5;
 vec3 s=cam*world;
 gl_Position=vec4((s.xy/span+offset)*vec2(1.125,2.),-s.z*.006,1.);
}
---
#version 330
in vec3 local,world;flat in vec3 prm;
out vec4 outcol;
uniform mat3 cam;uniform float t,rose;
float sq(float a){return a*a;}
void main(){
 vec3 p=local;vec3 v=normalize(vec3(0,0,1)*cam);
 vec3 n=normalize(p-clamp(p,-.87,.87));float id=prm.y;
 vec3 q=cam*world;
 vec3 r=cam*reflect(-v,n);
 float y=r.y+.016*q.y+.008*q.x+.09*id+.05*sin(.96*t+id*2.);
 float x=r.x+.012*q.x;
 float u=y+.36*x;
 float env=.24+.60*smoothstep(-.37,.34,u)+.52*exp(-sq((u+.37)*15.))+1.55*exp(-sq((u-.22)*17.))+2.3*exp(-sq((u-.67)*14.))+.7*exp(-sq((u+.03)*9.));
 float edge=1.-smoothstep(.83,.995,max(max(abs(n.x),abs(n.y)),abs(n.z)));
 float sweep=exp(-sq((q.x-.55*q.y-40.*sin(t*.64))*0.21));
 float cut=.65+.36*id+.19*sin(5.*id+t+q.x*.15);
 float ao=.66+.34*smoothstep(-11.,17.,q.z);
 vec3 gold=mix(vec3(.97,.50,.16),vec3(1.,.82,.53),id*.9);
 gold=mix(gold,vec3(1.,.23,.2)+id*vec3(0,.23,.14),rose);
 vec3 c=gold*(env*cut*ao+.12+.6*sweep)*(.59+.44*abs(dot(n,v)));
 c+=vec3(1.,.89,.70)*(max(0.,env-1.2)*.57+edge*(.33+1.7*max(0.,r.y)+sweep*1.6)+.21*sweep);
 c*=.79+.20*smoothstep(-1.,1.,dot(local,vec3(-.56,.85,.3)));
 if(prm.z>0.)c=mix(c,vec3(1.7,.046,.012),prm.z);
 if(prm.z<0.)c*=vec3(1.,1.23,1.65)*(-prm.z);
 float f=abs(dot(n,v));
 float shade=mix(.18,.85,pow(f,2.5))*(.56+.44*smoothstep(-9.,11.,q.z));
 vec3 toned=c*shade*.68;
 toned+=gold*(.02+.13*max(0.,dot(n,vec3(-.4,.8,.35))));
 toned+=vec3(1.,.72,.35)*edge*(.17+.65*max(0.,r.y));
 if(prm.z!=0.)toned=mix(toned,c,prm.z>0.?1.:.62);
 outcol=vec4(toned,1.);
}
