(function(root){
  'use strict';
  const pi=Math.PI, rad=pi/180, k=.75, R=k/4, A=pi/(2*Math.sqrt(k));
  const point=t=>[Math.cos(t),Math.sin(t)];
  const mul=([x,y],s)=>[x*s,y*s];
  const turn=([x,y],t)=>[x*Math.cos(t)-y*Math.sin(t),y*Math.cos(t)+x*Math.sin(t)];
  const cube=([x,y])=>[x**3-3*x*y*y,3*x*x*y-y**3];
  function trace(a,b){
    return [(Math.cos(a)+Math.cos(b)+Math.cos(a+b))/3,(Math.sin(a)+Math.sin(b)-Math.sin(a+b))/3];
  }
  function gcd(a,b){return b?gcd(b,a%b):a}
  function estimate(milli){
    if(!Number.isInteger(milli)||milli<0||milli>60)throw new RangeError('0..60');
    const x=4*milli/1000, F=x/Math.sqrt(6), B=x/2;
    const rhs=A*F*(1+2*R/k)+(B+2*R*R)/(2*k);
    return {x,F,B,rhs,R,margin:R-rhs,lower:!milli?16/3:rhs<R?k-2*R:null};
  }
  const model={trace,turn,cube,estimate,gcd};
  if(typeof module==='object' && module.exports){module.exports=model;return}
  const $=id=>document.getElementById(id);
  const defs={sides:[3,12,4],theta:[0,360,28],phi:[0,360,103],mag:[0,60,20]};
  const state=()=>Object.fromEntries(Object.keys(defs).map(n=>[n,Number($('ss-'+n).value)]));
  const put=(key,value)=>document.querySelectorAll('[data-value="'+key+'"]').forEach(e=>e.textContent=value);
  const xy=([x,y])=>[(165+132*x).toFixed(3),(158-132*y).toFixed(3)];
  function line(ps,cls,close=false){
    return '<path class="'+cls+'" d="M'+ps.map(p=>xy(p).join(',')).join('L')+(close?'Z':'')+'"/>';
  }
  function dots(ps,cls,r=3){return ps.map(p=>{const [x,y]=xy(p);return '<circle class="'+cls+'" cx="'+x+'" cy="'+y+'" r="'+r+'"/>'}).join('')}
  const arc=(n,fn)=>Array.from({length:n},(_,i)=>fn(i*2*pi/n));
  const axes='<path d="M19 158H311M165 12V304" class="ss-axis"/>';
  const boundary=line(arc(360,t=>trace(t,t)),'ss-rim',true);
  const grid=arc(18,t=>line(arc(120,b=>trace(t,b)),'ss-grid',true)).join('');
  const ring=axes+line(arc(120,t=>point(t)),'ss-ring',true);
  function draw(){
    const {sides,theta,phi,mag}=state(),en=document.documentElement.lang==='en';
    const fmt=(x,d=3)=>(Math.abs(x)<.5*10**(-d)?0:x).toFixed(d).replace('.',en?'.':',');
    const complex=([x,y])=>fmt(x)+(y<-.0005?' − ':' + ')+fmt(Math.abs(y))+'i';
    const copies=3/gcd(3,sides),s=arc(sides,t=>point(t+theta*rad));
    const z=trace(theta*rad,phi*rad),mod=Math.hypot(...z),orbit=arc(3,t=>turn(z,t));
    const e=estimate(mag);
    for(const [key,val] of Object.entries({sides,theta:theta+'°',phi:phi+'°',mag:fmt(mag/1000),copies,
      stabilizer:3/copies,z:complex(z),cube:complex(cube(z)),orbit:mod<1e-10?1:3,
      adj:fmt(9*mod**2-1),x:fmt(e.x),rhs:fmt(e.rhs,5),margin:fmt(e.margin,5),lower:e.lower===null?(en?'Unresolved':'Açık'):!mag?'16/3':'3/8',
      result:!mag?(en?'Exact · electric':'Tam değer · elektrik'):e.lower?(en?'Lower bound · draft':'Alt sınır · taslak'):(en?'Test inconclusive':'Ölçüt sonuç vermiyor')}))put(key,val);
    $('ss-polys').innerHTML=ring+Array.from({length:copies},(_,i)=>{
      const v=s.map(p=>turn(p,i*2*pi/3));return line(v,'ss-line ss-c'+i,true)+dots(v,'ss-c'+i);
    }).reverse().join('');
    $('ss-trace').innerHTML=ring+grid+boundary+line(orbit,'ss-orbit',true)+
      dots([z],'ss-c0',5)+dots(orbit.slice(1),'ss-c1',3.6)+dots([cube(z)],'ss-w',5.7);
    const x=24+mag*5,y=r=>59-340*r;
    const curve=Array.from({length:61},(_,i)=>(i?'L':'M')+(24+i*5)+' '+y(estimate(i).margin)).join(' ');
    $('ss-bound').innerHTML='<path class="ss-axis" d="M24 6V135M24 59H324"/><path d="'+curve+'" class="ss-line ss-c0"/><path class="ss-orbit" d="M'+x+' 8V135"/><circle cx="'+x+'" cy="'+y(e.margin)+'" r="5" class="ss-c2"/><text x="24" y="151">0</text><text x="325" y="151" text-anchor="end">λ = '+fmt(.06,2)+'</text><text x="14" y="63" text-anchor="end">0</text>';
    document.querySelectorAll('.ss-status').forEach(a=>a.classList.toggle('ss-open',e.lower===null));
    for(const id of Object.keys(defs))$('ss-'+id).setAttribute('aria-valuetext',document.querySelector('[data-value="'+id+'"]').textContent);
  }
  function load(){
    const p=new URLSearchParams(location.search);
    for(const [name,[lo,hi,d]] of Object.entries(defs)){
      const raw=p.get('ss_'+name);
      $('ss-'+name).value=/^\d{1,3}$/.test(raw)&&+raw>=lo&&+raw<=hi?+raw:d;
    }
    draw();
  }
  function update(){
    draw();const url=new URL(location.href);
    for(const [key,v] of Object.entries(state()))url.searchParams.set('ss_'+key,v);
    if(location.protocol!=='file:')history.replaceState(history.state,'',url);
  }
  for(const key of Object.keys(defs))$('ss-'+key).addEventListener('input',update);
  document.querySelectorAll('[data-shape-set]').forEach(b=>b.addEventListener('click',()=>{
    for(const p of b.dataset.shapeSet.split(',')){const [k,v]=p.split('=');$('ss-'+k).value=v}update();
  }));
  document.querySelectorAll('[data-ss-go]').forEach(b=>b.addEventListener('click',()=>{
    const [view,id]=b.dataset.ssGo.split('/');
    document.querySelector('.navbtn[data-view="'+view+'"]').click();
    if(id){const dest=$(id);if(dest.tagName==='DETAILS')dest.open=true;dest.focus({preventScroll:true});dest.scrollIntoView({block:'start',behavior:'instant'})}
  }));
  root.shapeSnapshot=()=>({model:'shape-su3-r1',...state(),...estimate(state().mag),scope:'finite graph, c=1, q<=4, no continuum claim'});
  $('ss-download').onclick=()=>{
    const a=document.createElement('a');
    a.href=URL.createObjectURL(new Blob([JSON.stringify({...root.shapeSnapshot(),url:location.href},null,2)],{type:'application/json'}));
    a.download='shape-su3-r1.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500);
  };
  window.addEventListener('popstate',load);
  new MutationObserver(draw).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  load();
})(globalThis);
