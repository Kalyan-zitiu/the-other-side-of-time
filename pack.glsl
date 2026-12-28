#version 330
uniform sampler2D src;
out vec4 o;
float Y(vec3 c){return .062745+.85882*dot(c,vec3(.2126,.7152,.0722));}
vec2 UV(vec3 c){return vec2(.50196)+.87843*vec2(dot(c,vec3(-.11457,-.38543,.5)),dot(c,vec3(.5,-.45415,-.04585)));}
void main(){
 ivec2 s=textureSize(src,0);
 int y=int(gl_FragCoord.y);int x=4*int(gl_FragCoord.x);
 if(y<s.y){
 ivec2 p=ivec2(x,s.y-1-y);
 o=vec4(Y(texelFetch(src,p,0).rgb),Y(texelFetch(src,p+ivec2(1,0),0).rgb),Y(texelFetch(src,p+ivec2(2,0),0).rgb),Y(texelFetch(src,p+ivec2(3,0),0).rgb));
 }else{
 vec2 p=vec2(x+1,s.y-1-2*(y-s.y));
 o=vec4(UV(texture(src,p/vec2(s)).rgb),UV(texture(src,(p+vec2(2,0))/vec2(s)).rgb));}
}
