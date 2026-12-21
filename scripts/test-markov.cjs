'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const html = fs.readFileSync('markov.html','utf8');
const code = html.split('<script>')[1].split('</script>')[0];
const dom = {};
const getElementById = id => {
  assert(html.includes('id="'+id+'"'));
  return dom[id] ||= {value:'25',addEventListener(){},setAttribute(k,v){this[k]=v;}};
};
const context=vm.createContext({URLSearchParams,location:new URL('https://example.org/?lang=en'),
  document:{getElementById,documentElement:{},querySelectorAll:()=>[]},window:{addEventListener(){}}});
vm.runInContext(code,context);
const fixed=dom.fund.d;
for (let step=1;step<=200;step++) {
  dom.rate.value=String(step);
  context.render(false);
  const s=step/100;
  let gap=Infinity;
  for(let p=0;p<=14;p++)for(let q=0;q<=14;q++)if(p+q){
    const c=(p*p+p*q+q*q+3*p+3*q)/3;
    gap=Math.min(gap,s*c/3+((p-q)%3===0?0:1-4*s/9));
  }
  assert.equal(dom.gap.textContent,gap.toFixed(2));
  assert.equal(dom.fund.d,fixed);
  assert.equal(dom.fund.d===dom.adj.d,step===100);
  const atOne=Number(dom.adj.d.split('L')[50].split(' ')[1]);
  assert(Math.abs((224-atOne)/200-Math.exp(-s))<1e-12);
}
console.log('Markov example: 200 slider settings, SU(3) weights through (14,14), t=1 and crossover passed.');
