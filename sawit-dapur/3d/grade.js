// Rupa "KLCC Filem": kedalaman fokus, high-frequency blur, chromatic aberration, halation, teal-amber, grain.
import * as T from './vendor/three.module.min.js';
export const LOOK={hf:.55,ca:.0055,halo:.55,grain:.045,vig:.42,split:1,dof:1};
const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const mk=(fs,u)=>new T.ShaderMaterial({vertexShader:vs,fragmentShader:'varying vec2 v;\n'+fs,uniforms:u,depthTest:false,depthWrite:false});
export class Grade{
 constructor(r,w,h){this.r=r;const o={type:T.HalfFloatType};
  this.a=new T.WebGLRenderTarget(w,h,{...o,samples:4});this.a.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);
  this.d=new T.WebGLRenderTarget(w,h,o);this.b=new T.WebGLRenderTarget(w>>2,h>>2,o);this.c=new T.WebGLRenderTarget(w>>2,h>>2,o);
  this.cam=new T.OrthographicCamera(-1,1,1,-1,0,1);this.s=new T.Scene();this.q=new T.Mesh(new T.PlaneGeometry(2,2));this.q.frustumCulled=false;this.s.add(this.q);
  const px=new T.Vector2(1/w,1/h);
  this.mD=mk(`uniform sampler2D t,z;uniform vec2 px;uniform float n,f,foc,amt;
   float lin(float d){float q=d*2.-1.;return 2.*n*f/(f+n-q*(f-n));}
   float coc(vec2 u){float d=lin(texture2D(z,u).x);return clamp(abs(d-foc)/d*amt,0.,14.);}
   vec3 S(vec2 u){vec3 c=texture2D(t,u).rgb;return vec3(c.r>=0.?min(c.r,10.):0.,c.g>=0.?min(c.g,10.):0.,c.b>=0.?min(c.b,10.):0.);}
   void main(){if(amt<=0.){gl_FragColor=vec4(S(v),1.);return;}float c=coc(v);vec4 s=vec4(S(v),1.);
   for(int i=1;i<30;i++){float a=float(i)*2.39996,r=sqrt(float(i)/30.)*14.;vec2 u=v+vec2(cos(a),sin(a))*r*px;
    float k=max(c,0.)>=r?1.:0.;float cs=coc(u);float w=(cs>=r||k>.5)?step(r,max(min(cs,c+2.),0.)):0.;s+=vec4(S(u),1.)*w;}
   gl_FragColor=vec4(s.rgb/s.a,1.);}`,{t:{},z:{},px:{value:px},n:{value:1},f:{value:1},foc:{value:1},amt:{value:0}});
  this.mB=mk(`uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 s=vec3(0.);float W=0.;
   for(int i=-12;i<=12;i++){float w=exp(-float(i*i)/60.);vec3 c=texture2D(t,v+d*float(i)).rgb;c=max(min(c,vec3(12.))-th,0.);s+=c*w;W+=w;}gl_FragColor=vec4(s/W,1.);}`,{t:{},d:{value:new T.Vector2()},th:{value:0}});
  this.mF=mk(`uniform sampler2D t,b;uniform vec2 px;uniform float hf,ca,halo,grain,vig,split,fr,expo,on;
   vec3 soft(vec2 u,float edge){vec3 c=texture2D(t,u).rgb,l=c*4.;float r=1.1+edge*2.2;
    for(int i=0;i<8;i++){float a=float(i)*.7854;l+=texture2D(t,u+vec2(cos(a),sin(a))*px*r).rgb*(1.+float(i%2)*.6);}l/=14.4;
    return l+(c-l)*(1.-hf*(.75+edge*.6));}
   vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
   float h(vec2 p){p=fract(p*vec2(.1031,.1030)+fr*.0137);p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
   void main(){vec2 c=v-.5;float e=dot(c,c)*2.;vec3 k;
    if(on<.5){k=pow(aces(texture2D(t,v).rgb*expo),vec3(1./2.2));gl_FragColor=vec4(k,1.);return;}
    vec2 o=c*ca*(.35+e*2.4);
    k=vec3(soft(v+o,e).r,soft(v,e).g,soft(v-o,e).b);
    vec3 g=vec3(texture2D(b,v+o*2.).r,texture2D(b,v).g,texture2D(b,v-o*2.).b);
    k+=g*vec3(1.,.52,.30)*halo;k*=expo;k=aces(k);k=pow(k,vec3(1./2.2));
    float L=dot(k,vec3(.2126,.7152,.0722));
    vec3 sh=vec3(-.035,.006,.032),hi=vec3(.045,.012,-.045);
    k+=split*(sh*(1.-smoothstep(0.,.55,L))+hi*smoothstep(.4,.95,L));
    k=mix(vec3(L),k,.92);k=mix(k,k*k*(3.-2.*k),.28);k=k*.965+.018;
    k*=1.-vig*smoothstep(.18,1.05,e*1.25);
    float n=h(gl_FragCoord.xy)+h(gl_FragCoord.xy+17.3)-1.;k+=n*grain*(1.-L*.6);
    gl_FragColor=vec4(k,1.);}`,{t:{},b:{},px:{value:px},hf:{},ca:{},halo:{},grain:{},vig:{},split:{},fr:{value:0},expo:{value:1},on:{value:1}});
 }
 p(m,rt){this.q.material=m;this.r.setRenderTarget(rt);this.r.render(this.s,this.cam);}
 render(scene,cam,{on=1,frame=0,expo=1,focus=100,dof=0,look={}}={}){
  const L={...LOOK,...look};this.r.setRenderTarget(this.a);this.r.clear();this.r.render(scene,cam);
  let u=this.mD.uniforms;u.t.value=this.a.texture;u.z.value=this.a.depthTexture;u.n.value=cam.near;u.f.value=cam.far;u.foc.value=focus;u.amt.value=on?dof*L.dof:0;this.p(this.mD,this.d);
  u=this.mB.uniforms;u.t.value=this.d.texture;u.th.value=.85;u.d.value.set(1.2/this.b.width,0);this.p(this.mB,this.b);u.t.value=this.b.texture;u.th.value=0;u.d.value.set(0,1.2/this.b.height);this.p(this.mB,this.c);
  u=this.mF.uniforms;u.t.value=this.d.texture;u.b.value=this.c.texture;for(const k of['hf','ca','halo','grain','vig','split'])u[k].value=L[k];u.fr.value=frame;u.expo.value=expo;u.on.value=on;this.p(this.mF,null);
 }}
