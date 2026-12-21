'use strict';
const assert = require('node:assert/strict');
const {trace,turn,cube,estimate,gcd} = require('../assets/js/shape-space.js');
function near(a,b){ assert.ok(Math.abs(a-b)<1e-11, a+' vs '+b); }
function same(z,w){ near(z[0],w[0]); near(z[1],w[1]); }
const t = 2*Math.PI/3;
same(trace(0,t),[0,0]);
same(trace(0,0),[1,0]);
for(let i=0;i<72;i++) for(let j=0;j<72;j++){
  const a=i*Math.PI/36,b=j*Math.PI/36,z=trace(a,b);
  assert.ok(Math.hypot(...z)<=1+1e-12);
  same(z,trace(-a-b,a));
  same(trace(a+t,b+t),turn(z,t));
  same(cube(trace(a+t,b+t)),cube(z));
  near(9*Math.hypot(...cube(z))**(2/3)-1,2+2*(Math.cos(a-b)+Math.cos(2*a+b)+Math.cos(a+2*b)));
}
for(let m=3;m<=12;m++) assert.equal(new Set([0,m%3,2*m%3]).size,3/gcd(3,m));
const all=[], neutral=[];
for(let p=0;p<=6;p++) for(let q=0;q<=6;q++) if(p+q){
  const c=(p*p+q*q+p*q+3*(p+q))/3;
  all.push(c);
  if((p-q)%3===0) neutral.push(c);
}
near(4*Math.min(...all),estimate(0).lower);
near(4*Math.min(...neutral),12);
for(let l=0;l<=60;l++){
  const e=estimate(l);
  near(e.margin,9/64-4*l/1000*(3*Math.PI/(2*Math.sqrt(18))+1/3));
  assert.equal(e.lower,l===0?16/3:l<=24?3/8:null);
}
for(const l of [-1,61,1.5,NaN]) assert.throws(()=>estimate(l),RangeError);
console.log('shape-su3-r1: 5184 angle pairs, 10 polygons, Casimirs and 61 coupling settings passed');
