"use strict";
window.L = (function(){
  function el(id){return document.getElementById(id);}
  function v(id){var e=el(id);return e?parseFloat(e.value):0;}
  function s(id){var e=el(id);return e?e.value:"";}
  function chk(id){var e=el(id);return e?!!e.checked:false;}
  function fmt(x,d){return Number(x).toFixed(d===undefined?1:d);}
  function pct(x,d){return (x*100).toFixed(d===undefined?1:d)+"%";}
  function rng(seed){var a=seed>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;
    var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;
    return((t^t>>>14)>>>0)/4294967296;};}
  function gauss(r){var u=0,w=0;while(!u)u=r();while(!w)w=r();
    return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*w);}
  function cdf(x){var t=1/(1+0.2316419*Math.abs(x));
    var d=0.3989422804014327*Math.exp(-x*x/2);
    var p=d*t*(0.319381530+t*(-0.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429))));
    return x>0?1-p:p;}
  function softmax(logits,T){var m=Math.max.apply(null,logits);
    var ex=logits.map(function(z){return Math.exp((z-m)/T);});
    var sum=ex.reduce(function(a,b){return a+b;},0);
    return ex.map(function(e){return e/sum;});}
  function metric(k,val,sub){return '<div class="metric"><div class="k">'+k+
    '</div><div class="v">'+val+'</div>'+(sub?'<div class="s">'+sub+'</div>':'')+'</div>';}
  function ctx(id){var c=el(id);return c?c.getContext('2d'):null;}
  function clear(g,c){g.clearRect(0,0,c.width,c.height);}
  function bars(id,items,unit){
    var c=el(id);if(!c)return;var g=c.getContext('2d');clear(g,c);
    var W=c.width,H=c.height,Lm=150,Rm=70,Tm=14,rowH=(H-Tm-8)/Math.max(items.length,1);
    var max=0;items.forEach(function(it){max=Math.max(max,it.value);});
    if(it0max(items))max=it0max(items);
    g.font='14px sans-serif';
    items.forEach(function(it,i){
      var y=Tm+i*rowH, bh=Math.min(30,rowH*0.62);
      g.fillStyle='#3b2d5c';g.textAlign='right';
      g.fillText(it.label,Lm-8,y+bh/2+5);
      g.fillStyle='#ede9fe';g.fillRect(Lm,y,W-Lm-Rm,bh);
      g.fillStyle=it.color||'#6d28d9';
      g.fillRect(Lm,y,(W-Lm-Rm)*Math.max(0,Math.min(1,it.value/max)),bh);
      g.fillStyle='#241533';g.textAlign='left';
      g.fillText(it.text!==undefined?it.text:fmt(it.value,1)+(unit||''),Lm+(W-Lm-Rm)*Math.max(0,Math.min(1,it.value/max))+6,y+bh/2+5);
    });
  }
  function it0max(items){return items.length&&items[0].max?items[0].max:0;}
  function lines(id,series,opt){
    var c=el(id);if(!c)return;var g=c.getContext('2d');clear(g,c);
    opt=opt||{};var W=c.width,H=c.height,Lm=52,Rm=16,Tm=16,Bm=36;
    var xmax=opt.xmax,ymax=opt.ymax,ymin=opt.ymin||0;
    function X(x){return Lm+(W-Lm-Rm)*x/xmax;}
    function Y(y){return H-Bm-(H-Tm-Bm)*(y-ymin)/(ymax-ymin);}
    g.strokeStyle='#ddd6fe';g.lineWidth=1;g.font='12px sans-serif';g.fillStyle='#6b5b7a';
    for(var i=0;i<=4;i++){var yy=ymin+(ymax-ymin)*i/4;
      g.beginPath();g.moveTo(Lm,Y(yy));g.lineTo(W-Rm,Y(yy));g.stroke();
      g.textAlign='right';g.fillText(fmt(yy,opt.ydec||0),Lm-6,Y(yy)+4);}
    g.textAlign='center';
    for(var j=0;j<=4;j++){var xx=xmax*j/4;g.fillText(fmt(xx,opt.xdec||0),X(xx),H-Bm+18);}
    if(opt.xlabel)g.fillText(opt.xlabel,(Lm+W-Rm)/2,H-4);
    if(opt.markerX!==undefined){g.strokeStyle='#be185d';g.setLineDash([5,4]);
      g.beginPath();g.moveTo(X(opt.markerX),Tm);g.lineTo(X(opt.markerX),H-Bm);g.stroke();g.setLineDash([]);}
    series.forEach(function(sr){
      g.strokeStyle=sr.color;g.lineWidth=2.5;g.beginPath();
      sr.pts.forEach(function(p,i){if(i===0)g.moveTo(X(p[0]),Y(p[1]));else g.lineTo(X(p[0]),Y(p[1]));});
      g.stroke();
      if(sr.label){g.fillStyle=sr.color;g.textAlign='left';
        g.fillText(sr.label,Lm+8+ (sr.lx||0),Tm+14+(sr.ly||0));}
    });
  }
  function scatter(id,pts,opt){
    var c=el(id);if(!c)return;var g=c.getContext('2d');clear(g,c);
    opt=opt||{};var W=c.width,H=c.height,Lm=40,Rm=14,Tm=14,Bm=34;
    function X(x){return Lm+(W-Lm-Rm)*x;}
    function Y(y){return H-Bm-(H-Tm-Bm)*y;}
    g.strokeStyle='#ddd6fe';g.lineWidth=1;g.strokeRect(Lm,Tm,W-Lm-Rm,H-Tm-Bm);
    g.font='12px sans-serif';g.fillStyle='#6b5b7a';g.textAlign='center';
    if(opt.xlabel)g.fillText(opt.xlabel,(Lm+W)/2,H-6);
    if(opt.ylabel){g.save();g.translate(13,(Tm+H-Bm)/2);g.rotate(-Math.PI/2);
      g.fillText(opt.ylabel,0,0);g.restore();}
    if(opt.boundary){g.strokeStyle='#be185d';g.lineWidth=2.5;g.beginPath();
      for(var i=0;i<=60;i++){var x=i/60,y=opt.boundary(x);
        y=Math.max(0,Math.min(1,y));
        if(i===0)g.moveTo(X(x),Y(y));else g.lineTo(X(x),Y(y));}
      g.stroke();}
    pts.forEach(function(p){
      g.fillStyle=p.c;g.globalAlpha=p.a===undefined?0.85:p.a;
      g.beginPath();g.arc(X(Math.max(0,Math.min(1,p.x))),Y(Math.max(0,Math.min(1,p.y))),
        p.r||4.5,0,6.2832);g.fill();g.globalAlpha=1;});
  }
  function init(update){
    function run(){
      document.querySelectorAll('input[type=range]').forEach(function(inp){
        var out=el(inp.id+'Val');
        if(out)out.textContent=inp.value+(inp.dataset.unit||'');
      });
      update();
    }
    document.querySelectorAll('input,select,textarea').forEach(function(inp){
      inp.addEventListener('input',run);inp.addEventListener('change',run);
    });
    var btn=el('copyPrompt');
    if(btn)btn.addEventListener('click',function(){
      var t=el('promptText').textContent;
      function done(){btn.textContent='已複製';setTimeout(function(){btn.textContent='複製 prompt';},1600);}
      if(navigator.clipboard&&navigator.clipboard.writeText){
        navigator.clipboard.writeText(t).then(done,function(){fallback();});
      }else fallback();
      function fallback(){var ta=document.createElement('textarea');ta.value=t;
        document.body.appendChild(ta);ta.select();
        try{document.execCommand('copy');}catch(e){}
        document.body.removeChild(ta);done();}
    });
    run();
    return run;
  }
  return {el:el,v:v,s:s,chk:chk,fmt:fmt,pct:pct,rng:rng,gauss:gauss,cdf:cdf,
    softmax:softmax,metric:metric,bars:bars,lines:lines,scatter:scatter,init:init,ctx:ctx};
})();

/* Per-lab real view counter (GoatCounter public counts; 404 body = 0 views) */
document.addEventListener("DOMContentLoaded",function(){
 var nav=document.querySelector(".topbar nav"); if(!nav||document.getElementById("labVisits"))return;
 var pill=document.createElement("span"); pill.id="labVisits";
 pill.textContent="👁️ 真實瀏覽 … 次"; pill.title="本頁 GoatCounter 真實瀏覽次數";
 pill.style.cssText="margin-left:auto;padding:.3rem .75rem;border-radius:999px;font-size:.85rem;font-weight:700;white-space:nowrap;background:rgba(255,255,255,.16);color:#fff;border:1px solid rgba(255,255,255,.35)";
 nav.appendChild(pill);
 fetch("https://cavedu.goatcounter.com/counter/"+encodeURIComponent(location.pathname+location.search)+".json")
  .then(function(r){return r.json()})
  .then(function(d){var n=Number(String(d.count||"").replace(/[^0-9]/g,""));
   if(Number.isFinite(n))pill.textContent="👁️ 真實瀏覽 "+n.toLocaleString()+" 次";else pill.style.display="none"})
  .catch(function(){pill.style.display="none"});
});

/* Per-lab mischievous easter eggs (assets/fun-eggs-ai.js, daily batches) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/fun-eggs-ai.js?v=1";
 document.head.appendChild(s);
})();

/* Big easter egg B: 阿吉金句抽卡 (assets/ajige-quote-card.js) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/ajige-quote-card.js?v=2";
 document.head.appendChild(s);
})();
