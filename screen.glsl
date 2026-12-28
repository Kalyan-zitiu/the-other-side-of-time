#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0.,1.);}
---
#version 330
in vec2 uv;out vec4 frag;
uniform float t,clockA,rad,red,flash;
uniform vec2 center;
float hair(float r,float w){return 1.-smoothstep(w,w+.00085,abs(r));}
void main(){
 vec2 p=(uv-.5)*vec2(1.77778,1.)-center;
 float r=length(p);float a=atan(p.y,p.x);
 float flare=exp(-abs(p.y+.04)*8.-abs(p.x)*1.6);
 vec3 c=vec3(.0018,.0037,.008)+vec3(.012,.019,.032)*exp(-2.9*r)+vec3(.046,.022,.008)*flare;
 c+=vec3(.018,.009,.002)*exp(-length(p-vec2(-.29,.32))*4.);
 c+=red*vec3(.077,.004,.004)*exp(-r*3.);
 vec3 gold=vec3(.85,.49,.19);
 float u=r/rad;
 float line=hair(r-rad,.00020)+hair(r-rad-.008,.00015)*.3+hair(r-rad+.036,.00014)*.38+hair(r-rad-.059,.00015)*.22;
 float h=a+t*.028;float ang=h/6.283185;
 float tick=abs(fract(ang*240.+.5)-.5);
 float major=abs(fract(ang*60.+.5)-.5);
 float big=abs(fract(ang*12.+.5)-.5);
 float d=rad-r;
 if(d>.005&&d<.031){
  line+=float(tick<.036&&d<.011)*.55+float(major<.012&&d<.019)*.75+float(big<.0045)*1.8;
 }
 float spot=pow(.5+.5*cos(3.*a+t*.34),8.);
 c+=clockA*gold*((line)*(.076+spot*.6)+.018*exp(-abs(r-rad)*80.));
 c+=clockA*gold*.53*exp(-length(vec2(r-rad,mod(a+.4*t,1.5708)-.7854)*vec2(185,34)));
 c+=flash*vec3(1.,.61,.27)*exp(-r*3.);
 frag=vec4(c,1.);
}
---
#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D src;
uniform vec2 stepv;
void main(){
 vec3 c=texture(src,uv).rgb*.227;
 c+=.3162*(texture(src,uv+stepv*1.3846).rgb+texture(src,uv-stepv*1.3846).rgb);
 c+=.0703*(texture(src,uv+stepv*3.2308).rgb+texture(src,uv-stepv*3.2308).rgb);
 frag=vec4(c,1.);
}
---
#version 330
in vec2 uv;out vec4 frag;
uniform sampler2D src,halo,haze,art,subs;
uniform float ta,sa,fade,grain,drift;
vec3 film(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){
 vec3 c=texture(src,uv).rgb;
 vec3 b=texture(halo,uv).rgb;vec3 e=texture(haze,uv).rgb;
 c+=max(b-.38,0.)*.16+e*.092;
 c=pow(film(c),vec3(.4545));
 c*=1.-.76*dot(uv-.5,uv-.5);
 vec2 xy=vec2(uv.x,1.-uv.y);
 vec4 artp=texture(art,xy+vec2(0.,drift));
 c=mix(c,artp.rgb,artp.a*ta);
 vec2 st=(xy-vec2(0.,.84))*vec2(1.,8.);
 if(st.y>0.&&st.y<1.){
 vec4 sub=texture(subs,st);c=mix(c,sub.rgb,sub.a*sa);}
 c+=(fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))+grain))-.5)*.010;
 frag=vec4(c*fade,1.);
}
---
#version 330
in vec3 a;in vec4 b;out vec3 col;uniform float scale;
void main(){gl_Position=vec4(a.xy*vec2(1.125,2.),0.,1.);gl_PointSize=max(1.,a.z*scale);col=b.rgb*b.w;}
---
#version 330
in vec3 col;out vec4 frag;
void main(){vec2 z=gl_PointCoord*2.-1.;float r=dot(z,z);frag=vec4(col*(exp(-r*9.)+.12*exp(-r*3.)),0.);}
