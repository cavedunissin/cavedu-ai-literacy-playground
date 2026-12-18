#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CAVEDU AI Literacy Playground 產生器（資料驅動，可重跑、產出一致）。
用法：python3 generate.py  → 產出 index.html、labs/*.html、assets/lab.css、assets/lab.js、README.md
純靜態、無 build、無外部 CDN。"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))

CATS = [
    ("A", "資料與學習", "AI 怎麼學", "#0e7c86"),
    ("B", "生成式 AI 與語言模型", "模型怎麼生成", "#1d6fb8"),
    ("C", "影像、聲音與多模態", "AI 怎麼感知", "#7a5ea8"),
    ("D", "判斷與查證", "數字素養", "#c2622d"),
    ("E", "倫理、隱私與安全", "安全地用", "#b03a5b"),
    ("F", "用 AI 做事", "工作流與 Agent", "#3d7a3a"),
]
CAT = {c[0]: c for c in CATS}

CSS = r"""
:root{--ink:#14202e;--muted:#5a6b7c;--line:#d8e2ea;--bg:#f4f7fa;--card:#fff;
--navy:#0d2b45;--teal:#0e7c86;--accent:#0e7c86}
*{box-sizing:border-box}
body{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;
background:var(--bg);color:var(--ink);line-height:1.65}
a{color:var(--teal)}
.topbar{background:var(--navy);color:#eaf2f8;padding:.55rem 1rem;font-size:.9rem}
.topbar nav{max-width:1080px;margin:0 auto;display:flex;flex-wrap:wrap;gap:.4rem 1.2rem}
.topbar a{color:#bfe3ea;text-decoration:none}
.topbar a:hover{text-decoration:underline}
.topbar .brand{color:#fff;font-weight:700;margin-right:.6rem}
.wrap{max-width:1080px;margin:0 auto;padding:1.2rem 1rem 3rem}
.hero{padding:1.6rem 0 .4rem}
.hero h1{margin:.1rem 0 .4rem;font-size:2rem;color:var(--navy);letter-spacing:.02em}
.hero p{margin:.2rem 0;color:var(--muted);max-width:44em}
.hero .count{font-size:1.05rem;color:var(--ink)}
.hero .count b{color:var(--teal);font-size:1.5rem}
.toolbar{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0 .4rem}
.filters{display:flex;flex-wrap:wrap;gap:.4rem}
.filters button{border:1px solid var(--line);background:#fff;border-radius:999px;
padding:.32rem .85rem;cursor:pointer;font:inherit;font-size:.92rem}
.filters button.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.search{flex:1 1 220px;max-width:340px;margin-left:auto}
.search input{width:100%;padding:.5rem .8rem;border:1px solid var(--line);border-radius:8px;font:inherit}
.showing{color:var(--muted);font-size:.92rem;margin:.3rem 0 .8rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:.9rem}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--c,#0e7c86);
border-radius:10px;padding:.95rem 1rem;text-decoration:none;color:var(--ink);display:block}
.card:hover{border-color:#a9c4d4;box-shadow:0 2px 10px rgba(13,43,69,.08)}
.card .tag{display:inline-block;font-size:.78rem;color:#fff;background:var(--c,#0e7c86);
border-radius:4px;padding:.05rem .45rem;margin-bottom:.45rem}
.card h3{margin:.1rem 0 .35rem;font-size:1.05rem;color:var(--navy)}
.card p{margin:0;font-size:.9rem;color:var(--muted)}
.card .meta{margin-top:.55rem;font-size:.82rem;color:var(--muted)}
footer.site{border-top:1px solid var(--line);margin-top:2.5rem;padding-top:1rem;
color:var(--muted);font-size:.9rem}
.crumb{font-size:.92rem;margin-bottom:.4rem}
h1.lab{color:var(--navy);font-size:1.7rem;margin:.2rem 0 .6rem}
.catline{color:var(--muted);font-size:.92rem}
.meta-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.8rem;margin:1rem 0}
.meta-box{background:#fff;border:1px solid var(--line);border-radius:10px;padding:.8rem 1rem}
.meta-box h4{margin:0 0 .3rem;font-size:.85rem;color:var(--teal);letter-spacing:.06em}
.meta-box p{margin:0;font-size:.95rem}
.panel{background:#fff;border:1px solid var(--line);border-radius:12px;padding:1.1rem;margin:1rem 0}
.panel h2{margin:.1rem 0 .8rem;font-size:1.15rem;color:var(--navy)}
.controls{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.8rem 1.4rem;margin-bottom:1rem}
.ctrl{display:block;font-size:.94rem}
.ctrl>span{display:flex;justify-content:space-between;gap:.6rem;margin-bottom:.25rem}
.ctrl b{color:var(--teal);font-variant-numeric:tabular-nums}
.ctrl input[type=range]{width:100%;accent-color:var(--teal)}
.ctrl select,.ctrl input[type=text],.ctrl textarea{width:100%;padding:.45rem .6rem;
border:1px solid var(--line);border-radius:8px;font:inherit;background:#fff}
.ctrl textarea{min-height:4.2em;resize:vertical}
.check{display:flex;gap:.5rem;align-items:flex-start;font-size:.94rem;padding:.25rem 0}
.check input{margin-top:.35rem;accent-color:var(--teal);width:1.05rem;height:1.05rem}
.btn{background:var(--navy);color:#fff;border:0;border-radius:8px;padding:.5rem 1.1rem;
font:inherit;cursor:pointer}
.btn:hover{background:#15406a}
.btn.ghost{background:#fff;color:var(--navy);border:1px solid var(--line)}
.btnrow{display:flex;gap:.6rem;flex-wrap:wrap;margin:.4rem 0 1rem}
canvas.viz{width:100%;height:auto;background:#fbfdfe;border:1px solid var(--line);border-radius:8px}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.7rem;margin-top:1rem}
.metric{background:#eef5f7;border-radius:8px;padding:.6rem .8rem}
.metric .k{font-size:.8rem;color:var(--muted)}
.metric .v{font-size:1.25rem;font-weight:700;color:var(--navy);font-variant-numeric:tabular-nums}
.metric .s{font-size:.82rem;color:var(--muted)}
.note{font-size:.92rem;color:var(--muted)}
.out{background:#f7fafc;border:1px solid var(--line);border-radius:8px;padding:.8rem 1rem;
margin-top:.8rem;white-space:pre-wrap;word-break:break-word;font-size:.95rem}
.chips{display:flex;flex-wrap:wrap;gap:.3rem;margin-top:.6rem}
.chip{background:#e3eff4;border:1px solid #c3d9e4;border-radius:5px;padding:.08rem .45rem;font-size:.88rem}
table.tbl{border-collapse:collapse;margin-top:.8rem;font-size:.93rem}
table.tbl th,table.tbl td{border:1px solid var(--line);padding:.35rem .7rem;text-align:right}
table.tbl th{background:#eef5f7;text-align:center}
.promptbox{background:#0d2b45;color:#eaf2f8;border-radius:12px;padding:1.1rem;margin:1rem 0}
.promptbox h2{margin:.1rem 0 .6rem;font-size:1.1rem;color:#fff}
.promptbox pre{white-space:pre-wrap;word-break:break-word;font:inherit;font-size:.94rem;margin:0 0 .8rem}
.promptbox .btn{background:var(--teal)}
.closing{font-size:1.05rem;border-left:4px solid var(--teal);padding:.4rem 0 .4rem 1rem;margin:1.4rem 0}
@media(max-width:640px){.hero h1{font-size:1.55rem}h1.lab{font-size:1.4rem}
.search{margin-left:0;max-width:none}.wrap{padding:.9rem .8rem 2.4rem}}
"""

LAB_JS = r"""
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
      g.fillStyle='#33475c';g.textAlign='right';
      g.fillText(it.label,Lm-8,y+bh/2+5);
      g.fillStyle='#e6eef3';g.fillRect(Lm,y,W-Lm-Rm,bh);
      g.fillStyle=it.color||'#0e7c86';
      g.fillRect(Lm,y,(W-Lm-Rm)*Math.max(0,Math.min(1,it.value/max)),bh);
      g.fillStyle='#14202e';g.textAlign='left';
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
    g.strokeStyle='#c9d6e0';g.lineWidth=1;g.font='12px sans-serif';g.fillStyle='#5a6b7c';
    for(var i=0;i<=4;i++){var yy=ymin+(ymax-ymin)*i/4;
      g.beginPath();g.moveTo(Lm,Y(yy));g.lineTo(W-Rm,Y(yy));g.stroke();
      g.textAlign='right';g.fillText(fmt(yy,opt.ydec||0),Lm-6,Y(yy)+4);}
    g.textAlign='center';
    for(var j=0;j<=4;j++){var xx=xmax*j/4;g.fillText(fmt(xx,opt.xdec||0),X(xx),H-Bm+18);}
    if(opt.xlabel)g.fillText(opt.xlabel,(Lm+W-Rm)/2,H-4);
    if(opt.markerX!==undefined){g.strokeStyle='#b03a5b';g.setLineDash([5,4]);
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
    g.strokeStyle='#c9d6e0';g.lineWidth=1;g.strokeRect(Lm,Tm,W-Lm-Rm,H-Tm-Bm);
    g.font='12px sans-serif';g.fillStyle='#5a6b7c';g.textAlign='center';
    if(opt.xlabel)g.fillText(opt.xlabel,(Lm+W)/2,H-6);
    if(opt.ylabel){g.save();g.translate(13,(Tm+H-Bm)/2);g.rotate(-Math.PI/2);
      g.fillText(opt.ylabel,0,0);g.restore();}
    if(opt.boundary){g.strokeStyle='#b03a5b';g.lineWidth=2.5;g.beginPath();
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
"""

LABS = []

def lab(**kw):
    LABS.append(kw)

# ============ A 資料與學習 ============
lab(cat="A", slug="training-data-bias", title="訓練資料偏了，模型就偏了",
 blurb="挑訓練樣本組成，看錯誤集中在誰身上。",
 goal="理解訓練資料的組成比例如何決定模型對不同族群的錯誤率。",
 myth="「資料越多越好」——組成比數量重要，少數族群樣本太少，模型就學不好那一群。",
 teacher="如果總樣本數加倍、但比例不變，少數族群的錯誤率會改善多少？為什麼？",
 time="12 分鐘", closing="先問資料裡有誰、缺了誰，再問模型準不準。",
 controls="「甲族群佔訓練資料比例」滑桿（5–95%）、「訓練樣本總數」滑桿（50–2000 筆）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>甲族群佔訓練資料比例 <b id="shareVal"></b></span>
<input type="range" id="share" min="5" max="95" step="1" value="85" data-unit="%"></label>
<label class="ctrl"><span>訓練樣本總數 <b id="totalVal"></b></span>
<input type="range" id="total" min="50" max="2000" step="50" value="500" data-unit=" 筆"></label>
</div>
<canvas class="viz" id="viz" width="680" height="240"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">情境：辨識系統要服務甲、乙兩族群，實際使用時兩族群各佔一半。模型對某族群的準確率隨該族群樣本數增加而趨近上限（學習曲線 1−e<sup>−n/120</sup> 型），樣本太少就學不起來。</p>
""",
 js=r"""
function accOf(n){return 0.55+0.43*(1-Math.exp(-n/120));}
function updateLab(){
  var share=L.v('share')/100,total=L.v('total');
  var nA=total*share,nB=total*(1-share);
  var accA=accOf(nA),accB=accOf(nB),overall=(accA+accB)/2;
  L.bars('viz',[
    {label:'甲族群準確率',value:accA*100,max:100,color:'#0e7c86',text:L.pct(accA)},
    {label:'乙族群準確率',value:accB*100,max:100,color:'#c2622d',text:L.pct(accB)},
    {label:'整體準確率（各半）',value:overall*100,max:100,color:'#0d2b45',text:L.pct(overall)},
    {label:'兩族群差距',value:Math.abs(accA-accB)*100,max:100,color:'#b03a5b',text:L.fmt(Math.abs(accA-accB)*100,1)+' 個百分點'}
  ]);
  L.el('metrics').innerHTML=
    L.metric('甲族群樣本',Math.round(nA)+' 筆','準確率 '+L.pct(accA))+
    L.metric('乙族群樣本',Math.round(nB)+' 筆','準確率 '+L.pct(accB))+
    L.metric('整體準確率',L.pct(overall),'使用情境兩族群各半')+
    L.metric('錯誤集中度',L.pct((1-Math.min(accA,accB))/((1-accA)+(1-accB))),'全部錯誤中落在弱勢族群的比例');
}
L.init(updateLab);
""")

lab(cat="A", slug="draw-decision-boundary", title="自己畫分類邊界",
 blurb="拖動直線與曲線，把兩類點分開，算準確率。",
 goal="理解分類模型做的事是切出一條邊界，而不是「看懂」每個點。",
 myth="「AI 分類是看懂了」——其實它只是在特徵空間裡切邊界，邊界切錯就整片錯。",
 teacher="哪一條邊界準確率最高？它看起來「合理」嗎？換一批新資料還會準嗎？",
 time="12 分鐘", closing="分類＝切邊界；邊界的位置，就是模型的全部判斷。",
 controls="「邊界斜率」滑桿（−2 到 2）、「邊界位置」滑桿（0–1）、「邊界彎曲程度」滑桿（−1.5 到 1.5）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>邊界斜率 <b id="slopeVal"></b></span>
<input type="range" id="slope" min="-2" max="2" step="0.05" value="0.6"></label>
<label class="ctrl"><span>邊界位置（截距） <b id="interceptVal"></b></span>
<input type="range" id="intercept" min="0" max="1" step="0.01" value="0.25"></label>
<label class="ctrl"><span>邊界彎曲程度 <b id="curveVal"></b></span>
<input type="range" id="curve" min="-1.5" max="1.5" step="0.05" value="0"></label>
</div>
<canvas class="viz" id="viz" width="680" height="400"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">青色與橘色是兩類資料點（各 70 個，固定隨機種子）。紅線是你的分類邊界：線以上判青色、以下判橘色。調三個滑桿，把準確率推到最高。</p>
""",
 js=r"""
var pts=[];(function(){var r=L.rng(42);
  for(var i=0;i<70;i++)pts.push({x:0.36+L.gauss(r)*0.15,y:0.66+L.gauss(r)*0.15,cls:1});
  for(var j=0;j<70;j++)pts.push({x:0.64+L.gauss(r)*0.15,y:0.34+L.gauss(r)*0.15,cls:0});
})();
function updateLab(){
  var m=L.v('slope'),b=L.v('intercept'),c=L.v('curve');
  function boundary(x){return m*(x-0.5)+b+0.5+c*Math.pow(x-0.5,2)*2;}
  var tp=0,fp=0,tn=0,fn=0;
  var draw=pts.map(function(p){
    var pred=p.y>boundary(p.x)?1:0;
    if(pred===1&&p.cls===1)tp++;else if(pred===1)fp++;
    else if(p.cls===1)fn++;else tn++;
    var wrong=pred!==p.cls;
    return {x:p.x,y:p.y,c:p.cls?'#0e7c86':'#c2622d',r:wrong?7:4.5,a:wrong?1:0.75};
  });
  L.scatter('viz',draw,{boundary:boundary,xlabel:'特徵 1',ylabel:'特徵 2'});
  var acc=(tp+tn)/pts.length;
  L.el('metrics').innerHTML=
    L.metric('準確率',L.pct(acc),(tp+tn)+' / '+pts.length+' 個點分對')+
    L.metric('青色被誤判',fn+' 個','假陰性')+
    L.metric('橘色被誤判',fp+' 個','假陽性')+
    L.metric('邊界型式',Math.abs(c)<0.05?'直線':'曲線','彎曲程度 '+L.fmt(c,2));
}
L.init(updateLab);
""")

lab(cat="A", slug="overfitting", title="過擬合：背答案的學生",
 blurb="調模型複雜度，看訓練誤差與測試誤差分岔。",
 goal="看懂訓練誤差一路下降、測試誤差先降後升的過擬合曲線。",
 myth="「訓練分數高＝學得好」——複雜度太高只是把噪聲也背下來，新題目反而更差。",
 teacher="測試誤差最低點在哪個複雜度？再往右加複雜度，買到的是什麼？",
 time="10 分鐘", closing="背下考古題不等於學會；要看沒看過的題目考幾分。",
 controls="「模型複雜度」滑桿（1–15）、「資料噪聲」滑桿（0–50%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>模型複雜度 <b id="kVal"></b></span>
<input type="range" id="k" min="1" max="15" step="0.5" value="3"></label>
<label class="ctrl"><span>資料噪聲 <b id="noiseVal"></b></span>
<input type="range" id="noise" min="0" max="50" step="1" value="15" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">青線＝訓練誤差（看過的題目），橘線＝測試誤差（沒看過的題目）。紅色虛線是你選的複雜度。噪聲越大，過擬合來得越早、越嚴重。</p>
""",
 js=r"""
function trainErr(k,noise){return 2+noise*0.25*Math.exp(-k/3)+14*Math.exp(-k/2.2);}
function testErr(k,noise){
  var bias=14*Math.exp(-k/2.2);
  var variance=(0.10+noise*0.012)*Math.pow(Math.max(0,k-2),1.7);
  return 2+noise*0.3+bias+variance;
}
function updateLab(){
  var k=L.v('k'),noise=L.v('noise');
  var tr=[],te=[],bestK=1,bestE=1e9;
  for(var x=1;x<=15.001;x+=0.25){
    tr.push([x,trainErr(x,noise)]);te.push([x,testErr(x,noise)]);
    if(testErr(x,noise)<bestE){bestE=testErr(x,noise);bestK=x;}
  }
  L.lines('viz',[
    {pts:tr,color:'#0e7c86',label:'訓練誤差',lx:0,ly:0},
    {pts:te,color:'#c2622d',label:'測試誤差',lx:90,ly:0}
  ],{xmax:15,ymax:32,markerX:k,xlabel:'模型複雜度',ydec:0});
  L.el('metrics').innerHTML=
    L.metric('訓練誤差',L.fmt(trainErr(k,noise),1)+'%','看過的題目')+
    L.metric('測試誤差',L.fmt(testErr(k,noise),1)+'%','沒看過的題目')+
    L.metric('落差',L.fmt(testErr(k,noise)-trainErr(k,noise),1)+' 個百分點','落差大＝在背答案')+
    L.metric('最佳複雜度','約 '+L.fmt(bestK,1),'測試誤差最低 '+L.fmt(bestE,1)+'%');
}
L.init(updateLab);
""")

lab(cat="A", slug="feature-selection", title="特徵選錯，全盤皆錯",
 blurb="只用顏色、只用形狀或兩者都用，來分蘋果與橘子。",
 goal="理解模型只能用你給的特徵做判斷，特徵沒鑑別力，再強的模型也沒用。",
 myth="「AI 看到的和人看到的一樣」——它只看到你餵給它的數字欄位。",
 teacher="只用顏色時為什麼分不好？現實中哪些欄位看似有用、其實是假線索？",
 time="10 分鐘", closing="模型的天花板，在選特徵那一刻就決定了。",
 controls="「使用特徵」選單（只用顏色／只用形狀／顏色＋形狀）、「顏色重疊程度」滑桿（0–100%）、「形狀重疊程度」滑桿（0–100%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>使用特徵</span>
<select id="feat">
<option value="color">只用顏色</option>
<option value="shape">只用形狀</option>
<option value="both" selected>顏色＋形狀</option>
</select></label>
<label class="ctrl"><span>顏色重疊程度 <b id="colorOverlapVal"></b></span>
<input type="range" id="colorOverlap" min="0" max="100" step="1" value="70" data-unit="%"></label>
<label class="ctrl"><span>形狀重疊程度 <b id="shapeOverlapVal"></b></span>
<input type="range" id="shapeOverlap" min="0" max="100" step="1" value="20" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="400"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">青點＝蘋果、橘點＝橘子，各 80 顆。分類器用「最近類別中心」判斷，只看你選的特徵。重疊程度越高，兩類在該特徵上越分不開。</p>
""",
 js=r"""
var base=[];(function(){var r=L.rng(7);
  for(var i=0;i<80;i++)base.push({cls:1,gc:L.gauss(r),gs:L.gauss(r)});
  for(var j=0;j<80;j++)base.push({cls:0,gc:L.gauss(r),gs:L.gauss(r)});
})();
function updateLab(){
  var feat=L.s('feat'),co=L.v('colorOverlap')/100,so=L.v('shapeOverlap')/100;
  var sepC=1.6*(1-co),sepS=1.6*(1-so);
  var pts=base.map(function(p){
    var color=0.5+(p.cls?sepC:-sepC)/2*0.45+p.gc*0.11;
    var shape=0.5+(p.cls?sepS:-sepS)/2*0.45+p.gs*0.11;
    return {cls:p.cls,color:color,shape:shape};
  });
  function dist(p,cColor,cShape){
    var d=0;
    if(feat!=='shape')d+=Math.pow(p.color-cColor,2);
    if(feat!=='color')d+=Math.pow(p.shape-cShape,2);
    return d;
  }
  var cA={color:0.5+sepC*0.225,shape:0.5+sepS*0.225};
  var cO={color:0.5-sepC*0.225,shape:0.5-sepS*0.225};
  var correct=0;
  var draw=pts.map(function(p){
    var pred=dist(p,cA.color,cA.shape)<dist(p,cO.color,cO.shape)?1:0;
    if(pred===p.cls)correct++;
    return {x:p.color,y:p.shape,c:p.cls?'#0e7c86':'#c2622d',r:pred===p.cls?4.5:7};
  });
  L.scatter('viz',draw,{xlabel:'顏色（紅 ← → 橘）',ylabel:'形狀（圓 ← → 扁）'});
  L.el('metrics').innerHTML=
    L.metric('分類準確率',L.pct(correct/pts.length),correct+' / '+pts.length+' 顆分對')+
    L.metric('使用的特徵',feat==='both'?'顏色＋形狀':(feat==='color'?'只用顏色':'只用形狀'),'其餘資訊模型看不到')+
    L.metric('顏色鑑別力',L.pct(1-co),'重疊 '+L.fmt(co*100,0)+'%')+
    L.metric('形狀鑑別力',L.pct(1-so),'重疊 '+L.fmt(so*100,0)+'%');
}
L.init(updateLab);
""")

lab(cat="A", slug="label-noise", title="標籤標錯會怎樣",
 blurb="注入標籤錯誤，看準確率在哪裡開始崩壞。",
 goal="量化標籤錯誤率對模型最終準確率的傷害，知道品質控管的價值。",
 myth="「標籤是真理」——標籤是人標的，標錯的比例直接變成模型的錯誤下限。",
 teacher="標籤錯 10% 時，模型還救得回來嗎？錯 40% 呢？崩壞點在哪？",
 time="10 分鐘", closing="垃圾標籤進，垃圾判斷出——先顧標籤品質，再談模型。",
 controls="「標籤錯誤率」滑桿（0–50%）、「訓練樣本數」滑桿（200–5000 筆）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>標籤錯誤率 <b id="noiseVal"></b></span>
<input type="range" id="noise" min="0" max="50" step="1" value="10" data-unit="%"></label>
<label class="ctrl"><span>訓練樣本數 <b id="nVal"></b></span>
<input type="range" id="n" min="200" max="5000" step="100" value="1000" data-unit=" 筆"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">假設乾淨標籤時模型可達 96% 準確率。隨機標籤噪聲會把有效訊號稀釋為 (1−2×錯誤率)，錯誤率 50% 時標籤完全沒資訊。樣本越多，模型越能靠多數訊號平均掉一部分噪聲。</p>
""",
 js=r"""
function accAt(noise,n){
  var signal=Math.max(0,1-2*noise);
  var averaging=1-Math.exp(-n/1500);
  var effective=signal*(0.55+0.45*averaging);
  return 0.5+0.46*Math.pow(effective,0.8);
}
function updateLab(){
  var noise=L.v('noise')/100,n=L.v('n');
  var curve=[];
  for(var x=0;x<=50;x+=1)curve.push([x,accAt(x/100,n)*100]);
  L.lines('viz',[{pts:curve,color:'#0e7c86',label:'測試準確率 %'}],
    {xmax:50,ymax:100,ymin:40,markerX:noise*100,xlabel:'標籤錯誤率 %',ydec:0});
  var acc=accAt(noise,n),clean=accAt(0,n);
  L.el('metrics').innerHTML=
    L.metric('測試準確率',L.pct(acc),'乾淨標籤時 '+L.pct(clean))+
    L.metric('被標錯的樣本',Math.round(n*noise)+' 筆','共 '+n+' 筆')+
    L.metric('有效訊號',L.pct(Math.max(0,1-2*noise)),'50% 錯誤率時歸零')+
    L.metric('準確率損失',L.fmt((clean-acc)*100,1)+' 個百分點','靠加樣本只能救回一部分');
}
L.init(updateLab);
""")

lab(cat="A", slug="data-leakage", title="資料洩漏：偷看答案",
 blurb="讓測試集混入訓練，看分數灌水多少。",
 goal="分辨「真的變強」與「偷看答案灌水」的分數差別。",
 myth="「分數高就是模型強」——測試資料若洩漏進訓練，分數再高也只是背答案。",
 teacher="洩漏 30% 時灌水幾分？上線後遇到全新資料，分數會掉回哪裡？",
 time="10 分鐘", closing="先問測試集乾不乾淨，再相信那個漂亮分數。",
 controls="「測試集洩漏比例」滑桿（0–100%）、「模型真實實力」滑桿（50–95% 真實準確率）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>測試集洩漏比例 <b id="leakVal"></b></span>
<input type="range" id="leak" min="0" max="100" step="1" value="30" data-unit="%"></label>
<label class="ctrl"><span>模型真實實力（真實準確率） <b id="skillVal"></b></span>
<input type="range" id="skill" min="50" max="95" step="1" value="75" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="260"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">洩漏的那部分測試題，模型在訓練時看過，幾乎全對（98%）；沒洩漏的部分才是真實實力。報告分數＝兩者加權，上線分數只剩真實實力。</p>
""",
 js=r"""
function updateLab(){
  var leak=L.v('leak')/100,skill=L.v('skill')/100;
  var reported=leak*0.98+(1-leak)*skill;
  L.bars('viz',[
    {label:'報告上的分數',value:reported*100,max:100,color:'#0d2b45',text:L.pct(reported)},
    {label:'上線真實分數',value:skill*100,max:100,color:'#0e7c86',text:L.pct(skill)},
    {label:'灌水幅度',value:(reported-skill)*100,max:100,color:'#b03a5b',text:'+'+L.fmt((reported-skill)*100,1)+' 個百分點'}
  ]);
  L.el('metrics').innerHTML=
    L.metric('報告分數',L.pct(reported),'洩漏 '+L.fmt(leak*100,0)+'% 的測試題被背過')+
    L.metric('真實分數',L.pct(skill),'全新資料上只剩這個')+
    L.metric('灌水',L.fmt((reported-skill)*100,1)+' 個百分點','洩漏越多灌越兇')+
    L.metric('查核方法','切分紀錄','訓練／測試名單有無重疊');
}
L.init(updateLab);
""")

# ============ B 生成式 AI 與語言模型 ============
lab(cat="B", slug="next-token-prediction", title="下一個字猜猜看",
 blurb="看候選字機率，一步步把句子生成出來。",
 goal="理解語言模型是逐字預測下一個 token 的機率分布，不是查資料庫。",
 myth="「LLM 是查資料庫回答」——它每一步只做一件事：給每個候選字一個機率。",
 teacher="貪婪選最高機率與隨機抽樣，生成的句子性格差在哪？",
 time="12 分鐘", closing="生成＝一步一步猜下一個字，猜得像不像話，不等於說得對不對。",
 controls="「起始句子」選單（3 種）、「選字方式」選單（貪婪選最高／依機率抽樣）、「生成下一步」與「重來」按鈕",
 body=r"""
<div class="controls">
<label class="ctrl"><span>起始句子</span>
<select id="start">
<option value="0">今天天氣很好，我們決定去</option>
<option value="1">這道菜的關鍵是先把鍋子</option>
<option value="2">機器人走進教室，老師說</option>
</select></label>
<label class="ctrl"><span>選字方式</span>
<select id="mode">
<option value="greedy">貪婪：永遠選機率最高</option>
<option value="sample">抽樣：依機率隨機選</option>
</select></label>
</div>
<div class="btnrow">
<button class="btn" id="stepBtn" type="button">生成下一步</button>
<button class="btn ghost" id="resetBtn" type="button">重來</button>
</div>
<canvas class="viz" id="viz" width="680" height="300"></canvas>
<div class="out" id="sentence"></div>
<div class="metrics" id="metrics"></div>
<p class="note">長條是模型對「下一個詞」的機率分布（logits 經 softmax 正規化）。每按一次，選出的詞接回句子，分布重新計算——這就是生成式模型的全部動作。</p>
""",
 js=r"""
var STARTS=['今天天氣很好，我們決定去','這道菜的關鍵是先把鍋子','機器人走進教室，老師說'];
var TABLE={
 '去':[['公園',3.2],['海邊',2.6],['爬山',2.2],['夜市',1.4],['上班',0.6],['睡覺',-0.5]],
 '公園':[['散步',3.0],['野餐',2.4],['跑步',2.0],['放風箏',1.2],['開會',-0.8]],
 '海邊':[['看夕陽',2.8],['游泳',2.5],['撿貝殼',1.6],['釣魚',1.3],['寫作業',-1.0]],
 '爬山':[['看日出',2.6],['運動',2.2],['拍照',1.8],['迷路',0.4],['睡覺',-0.6]],
 '夜市':[['吃小吃',3.1],['逛街',2.3],['打彈珠',1.5],['買菜',0.8]],
 '散步':[['。',3.4],['，順便聊天',2.0],['，然後回家',1.7],['到天亮',-0.4]],
 '野餐':[['。',3.2],['，帶了三明治',2.1],['，看雲',1.5]],
 '熱':[['，再下油',3.0],['，才不會黏鍋',2.4],['，然後爆香蒜頭',2.0],['，直接加水',-0.6]],
 '說':[['：「大家好」',2.9],['：「開始上課」',2.5],['：「不要吵」',1.6],['：「放學了」',0.9],['：「晚安」',-0.2]]
};
var FALLBACK=[['。',2.6],['，然後',1.8],['，接著',1.4],['了',1.1],['，很有趣',0.7]];
var generated=[],steps=0;
function lastWord(){
  var s=STARTS[parseInt(L.s('start'),10)];
  var tail=generated.length?generated[generated.length-1]:s.slice(-1);
  return tail;
}
function distribution(){
  var key=lastWord();
  var cand=TABLE[key]||FALLBACK;
  var probs=L.softmax(cand.map(function(c){return c[1];}),1);
  return cand.map(function(c,i){return {word:c[0],p:probs[i]};});
}
function updateLab(){
  var dist=distribution();
  var items=dist.slice().sort(function(a,b){return b.p-a.p;}).map(function(d){
    return {label:d.word,value:d.p*100,max:100,color:'#1d6fb8',text:L.pct(d.p)};
  });
  L.bars('viz',items);
  var start=STARTS[parseInt(L.s('start'),10)];
  L.el('sentence').textContent=start+generated.join('');
  var top=dist.reduce(function(a,b){return b.p>a.p?b:a;});
  var entropy=-dist.reduce(function(a,d){return a+d.p*Math.log2(d.p);},0);
  L.el('metrics').innerHTML=
    L.metric('已生成步數',steps+' 步','每步只選一個詞')+
    L.metric('最高機率候選','「'+top.word+'」',L.pct(top.p))+
    L.metric('分布不確定度',L.fmt(entropy,2)+' bits','越高代表越難猜')+
    L.metric('選字方式',L.s('mode')==='greedy'?'貪婪':'抽樣',L.s('mode')==='greedy'?'每次結果相同':'每次可能不同');
}
L.el('stepBtn').addEventListener('click',function(){
  var dist=distribution(),pick;
  if(L.s('mode')==='greedy'){
    pick=dist.reduce(function(a,b){return b.p>a.p?b:a;});
  }else{
    var r=Math.random(),acc=0;pick=dist[dist.length-1];
    for(var i=0;i<dist.length;i++){acc+=dist[i].p;if(r<=acc){pick=dist[i];break;}}
  }
  generated.push(pick.word);steps++;
  if(steps>=14){generated=[];steps=0;}
  updateLab();
});
L.el('resetBtn').addEventListener('click',function(){generated=[];steps=0;updateLab();});
L.el('start').addEventListener('change',function(){generated=[];steps=0;});
L.init(updateLab);
""")

lab(cat="B", slug="temperature-sampling", title="Temperature 溫度旋鈕",
 blurb="調溫度重複抽樣，看輸出從穩定變發散。",
 goal="理解 temperature 如何縮放 softmax 分布，控制輸出的隨機程度。",
 myth="「回答每次不同＝壞掉」——那是抽樣設計，溫度就是它的旋鈕。",
 teacher="要寫公文與要想故事點子，溫度各該設多少？為什麼？",
 time="10 分鐘", closing="溫度不是聰明程度，是「敢不敢亂猜」的旋鈕。",
 controls="「Temperature」滑桿（0.1–2.0）、「抽樣次數」滑桿（20–500 次）、「重新抽樣」按鈕",
 body=r"""
<div class="controls">
<label class="ctrl"><span>Temperature <b id="tempVal"></b></span>
<input type="range" id="temp" min="0.1" max="2" step="0.05" value="0.7"></label>
<label class="ctrl"><span>抽樣次數 <b id="runsVal"></b></span>
<input type="range" id="runs" min="20" max="500" step="20" value="200" data-unit=" 次"></label>
</div>
<div class="btnrow"><button class="btn" id="resample" type="button">重新抽樣</button></div>
<canvas class="viz" id="viz" width="680" height="320"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">同一個 prompt「用一個詞形容大海：」，候選詞的原始分數（logits）固定。溫度低→分布變尖、幾乎都選「遼闊」；溫度高→分布變平、冷門詞也常被抽到。長條是實際抽樣頻率。</p>
""",
 js=r"""
var CANDS=[['遼闊',3.4],['深邃',2.7],['蔚藍',2.4],['平靜',1.7],['洶湧',1.2],['鹹鹹的',0.2],['會唱歌',-0.9]];
var seed=12345;
function updateLab(){
  var T=L.v('temp'),runs=L.v('runs');
  var probs=L.softmax(CANDS.map(function(c){return c[1];}),T);
  var r=L.rng(seed),counts=CANDS.map(function(){return 0;});
  for(var i=0;i<runs;i++){
    var x=r(),acc=0;
    for(var j=0;j<probs.length;j++){acc+=probs[j];if(x<=acc){counts[j]++;break;}}
  }
  var items=CANDS.map(function(c,j){
    return {label:c[0],value:counts[j]/runs*100,max:100,
      color:j===0?'#0d2b45':'#1d6fb8',
      text:L.pct(counts[j]/runs)+'（理論 '+L.pct(probs[j],0)+'）'};
  });
  L.bars('viz',items);
  var entropy=-probs.reduce(function(a,p){return a+p*Math.log2(p);},0);
  var unique=counts.filter(function(c){return c>0;}).length;
  L.el('metrics').innerHTML=
    L.metric('Temperature',L.fmt(T,2),T<0.4?'幾乎固定答案':(T>1.2?'高度發散':'平衡'))+
    L.metric('最熱門詞佔比',L.pct(Math.max.apply(null,counts)/runs),'理論機率 '+L.pct(probs[0]))+
    L.metric('出現過的詞',unique+' / '+CANDS.length+' 種','多樣性指標')+
    L.metric('分布熵',L.fmt(entropy,2)+' bits','溫度越高熵越大');
}
L.el('resample').addEventListener('click',function(){seed=Math.floor(Math.random()*1e9);updateLab();});
L.init(updateLab);
""")

lab(cat="B", slug="token-cost", title="Token 怎麼切、怎麼算錢",
 blurb="貼上中英文句子，看 token 切分與費用估算。",
 goal="理解 token 不是字也不是詞，並能估算一段文字的 token 數與成本。",
 myth="「一個字＝一個 token」——英文常一詞多 token，中文一字約一到兩個 token。",
 teacher="同一句話中英版 token 數差多少？對成本與 context 有什麼影響？",
 time="10 分鐘", closing="先估 token，再談成本與長度——它是 AI 世界的計量單位。",
 controls="「輸入文字」文字框、「每千 token 價格」滑桿（NT$0.1–10）、「範例」選單（中文／英文／程式碼）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>範例</span>
<select id="sample">
<option value="zh">中文段落</option>
<option value="en">英文段落</option>
<option value="code">程式碼</option>
</select></label>
<label class="ctrl"><span>每千 token 價格 <b id="priceVal"></b></span>
<input type="range" id="price" min="0.1" max="10" step="0.1" value="1" data-unit=" 元"></label>
</div>
<label class="ctrl"><span>輸入文字（可直接改）</span>
<textarea id="text">人工智慧正在改變教育，學生可以用 AI 練習寫作與程式設計，但查證能力比生成速度更重要。</textarea></label>
<div class="chips" id="chips"></div>
<div class="metrics" id="metrics"></div>
<p class="note">切分規則（教學用近似，接近常見 BPE 行為）：中文字一字約 1 token、常見標點 1 token；英文單字依長度切成約每 4 字母 1 token；數字每 1–3 位 1 token。實際模型切法略有差異，量級相同。</p>
""",
 js=r"""
var SAMPLES={
 zh:'人工智慧正在改變教育，學生可以用 AI 練習寫作與程式設計，但查證能力比生成速度更重要。',
 en:'Artificial intelligence is changing education. Students can practice writing and programming with AI, but verification matters more than generation speed.',
 code:'for (let i = 0; i < 10; i++) { console.log("hello", i * i); }'
};
function tokenize(text){
  var tokens=[],re=/[\u4e00-\u9fff]|[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9\u4e00-\u9fff]|\s+/g,m;
  while((m=re.exec(text))!==null){
    var t=m[0];
    if(/^\s+$/.test(t))continue;
    if(/^[A-Za-z]+$/.test(t)){
      var pieces=Math.max(1,Math.ceil(t.length/4));
      var per=Math.ceil(t.length/pieces);
      for(var i=0;i<t.length;i+=per)tokens.push(t.slice(i,i+per));
    }else if(/^[0-9]+$/.test(t)){
      for(var j=0;j<t.length;j+=3)tokens.push(t.slice(j,j+3));
    }else tokens.push(t);
  }
  return tokens;
}
function updateLab(){
  var text=L.s('text'),price=L.v('price');
  var tokens=tokenize(text);
  L.el('chips').innerHTML=tokens.slice(0,120).map(function(t){
    return '<span class="chip">'+t.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</span>';
  }).join('')+(tokens.length>120?'<span class="chip">…共 '+tokens.length+' 個</span>':'');
  var chars=text.replace(/\s/g,'').length;
  var cost=tokens.length/1000*price;
  L.el('metrics').innerHTML=
    L.metric('Token 數',tokens.length+' 個','字元數（不含空白）'+chars)+
    L.metric('每 token 平均字元',tokens.length?L.fmt(chars/tokens.length,2):'—','英文通常大於中文')+
    L.metric('本次費用','NT$ '+L.fmt(cost,4),'每千 token NT$ '+L.fmt(price,1))+
    L.metric('跑一萬次費用','NT$ '+L.fmt(cost*10000,1),'量大時 token 就是錢');
}
L.el('sample').addEventListener('change',function(){
  L.el('text').value=SAMPLES[L.s('sample')];updateLab();
});
L.init(updateLab);
""")

lab(cat="B", slug="context-window", title="Context Window 會忘記",
 blurb="塞入長對話，看最早的內容被擠出視窗。",
 goal="理解 context window 是有限的滑動視窗，超出部分模型真的看不到。",
 myth="「AI 記得整段對話」——視窗外的內容，對它來說不存在。",
 teacher="重要指示為什麼要放在最近的訊息、或重複提醒？",
 time="10 分鐘", closing="它不是忘了，是視窗裝不下——重要資訊要放在它看得到的地方。",
 controls="「Context 容量」滑桿（500–8000 token）、「對話訊息數」滑桿（4–60 則）、「每則訊息長度」滑桿（50–600 token）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>Context 容量 <b id="capVal"></b></span>
<input type="range" id="cap" min="500" max="8000" step="100" value="2000" data-unit=" token"></label>
<label class="ctrl"><span>對話訊息數 <b id="msgsVal"></b></span>
<input type="range" id="msgs" min="4" max="60" step="1" value="24" data-unit=" 則"></label>
<label class="ctrl"><span>每則訊息長度 <b id="lenVal"></b></span>
<input type="range" id="len" min="50" max="600" step="10" value="150" data-unit=" token"></label>
</div>
<canvas class="viz" id="viz" width="680" height="300"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">每格是一則訊息（第 1 則是你的重要指示）。青色＝還在視窗內、灰色＝已被擠出。系統提示通常固定保留，這裡只算對話部分。</p>
""",
 js=r"""
function updateLab(){
  var cap=L.v('cap'),msgs=L.v('msgs'),len=L.v('len');
  var total=msgs*len;
  var kept=Math.min(msgs,Math.floor(cap/len));
  var forgotten=msgs-kept;
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  var cols=12,cellW=(c.width-40)/cols,cellH=34;
  g.font='12px sans-serif';g.textAlign='center';
  for(var i=0;i<msgs;i++){
    var x=20+(i%cols)*cellW,y=20+Math.floor(i/cols)*(cellH+8);
    var alive=i>=forgotten;
    g.fillStyle=alive?(i===0?'#b03a5b':'#0e7c86'):'#cfd9e1';
    g.fillRect(x+2,y,cellW-4,cellH);
    g.fillStyle='#fff';
    g.fillText(i===0?'指示':'#'+(i+1),x+cellW/2,y+21);
  }
  var rows=Math.ceil(msgs/cols);
  g.fillStyle='#33475c';g.textAlign='left';
  g.fillText(forgotten>0?'灰色訊息已被擠出視窗，模型看不到':'全部訊息都在視窗內',20,20+rows*(cellH+8)+22);
  L.el('metrics').innerHTML=
    L.metric('對話總長',total.toLocaleString()+' token','容量 '+cap.toLocaleString())+
    L.metric('還看得到的訊息',kept+' / '+msgs+' 則','最近的 '+kept+' 則')+
    L.metric('已被擠出',forgotten+' 則',forgotten>0?'含最早的指示！':'尚未擠出')+
    L.metric('視窗使用率',L.pct(Math.min(1,total/cap),0),total>cap?'已溢出':'未溢出');
}
L.init(updateLab);
""")

lab(cat="B", slug="prompt-specificity", title="Prompt 具體度對照",
 blurb="同一個任務，規格寫多完整，產出差多少。",
 goal="把「問得好不好」拆成可檢查的規格欄位，量化完整度與返工次數。",
 myth="「問得短、答不好＝AI 不聰明」——多半是規格沒給，模型只能猜。",
 teacher="五個欄位裡，哪一個對你們的任務最關鍵？缺了它會猜錯什麼？",
 time="12 分鐘", closing="Prompt 不是咒語，是規格書——欄位齊全，返工自然少。",
 controls="「任務」選單（3 種）、五個規格欄位勾選（對象／格式／長度／範例／限制）、「任務複雜度」滑桿（1–5）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>任務</span>
<select id="task">
<option value="0">寫一封活動邀請信</option>
<option value="1">做一份簡報大綱</option>
<option value="2">寫一個小程式</option>
</select></label>
<label class="ctrl"><span>任務複雜度 <b id="cxVal"></b></span>
<input type="range" id="cx" min="1" max="5" step="1" value="3"></label>
</div>
<div id="fields">
<label class="check"><input type="checkbox" id="fAudience"> 對象：寫給誰、對方背景</label>
<label class="check"><input type="checkbox" id="fFormat"> 格式：段落／條列／表格等輸出形式</label>
<label class="check"><input type="checkbox" id="fLength"> 長度：字數、頁數或行數上限</label>
<label class="check"><input type="checkbox" id="fExample"> 範例：給一個想要的樣子</label>
<label class="check"><input type="checkbox" id="fLimit"> 限制：不要什麼、必須包含什麼</label>
</div>
<canvas class="viz" id="viz" width="680" height="230"></canvas>
<div class="out" id="assembled"></div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
var TASKS=[
 {name:'寫一封活動邀請信',parts:{fAudience:'對象：社區家長，多數沒接觸過程式',fFormat:'格式：主旨一行＋內文三段',fLength:'長度：300 字以內',fExample:'範例：語氣像「親愛的家長您好」開頭',fLimit:'限制：不提價格、必須含日期地點'}},
 {name:'做一份簡報大綱',parts:{fAudience:'對象：國中教師研習',fFormat:'格式：每頁標題＋3 個要點',fLength:'長度：10 頁以內',fExample:'範例：第一頁先丟一個問題',fLimit:'限制：不放程式碼、必須有討論頁'}},
 {name:'寫一個小程式',parts:{fAudience:'對象：初學者，要能看懂註解',fFormat:'格式：單一 HTML 檔、附說明',fLength:'長度：150 行以內',fExample:'範例：按鈕按下去顯示計數',fLimit:'限制：不用外部函式庫、必須處理空白輸入'}}
];
var WEIGHTS={fAudience:0.24,fFormat:0.22,fLength:0.16,fExample:0.2,fLimit:0.18};
function updateLab(){
  var task=TASKS[parseInt(L.s('task'),10)],cx=L.v('cx');
  var score=0,lines=['任務：'+task.name];
  Object.keys(WEIGHTS).forEach(function(k){
    if(L.chk(k)){score+=WEIGHTS[k];lines.push(task.parts[k]);}
  });
  var passProb=1/(1+Math.exp(-(score*6-cx*0.9-0.5)));
  var rework=(1-passProb)*4;
  L.bars('viz',[
    {label:'規格完整度',value:score*100,max:100,color:'#1d6fb8',text:L.pct(score,0)},
    {label:'一次合格機率',value:passProb*100,max:100,color:'#0e7c86',text:L.pct(passProb,0)},
    {label:'預期返工次數',value:rework,max:4,color:'#c2622d',text:L.fmt(rework,1)+' 次'}
  ]);
  L.el('assembled').textContent=lines.join('\n');
  L.el('metrics').innerHTML=
    L.metric('規格完整度',L.pct(score,0),'五欄位加權')+
    L.metric('一次合格機率',L.pct(passProb,0),'複雜度 '+cx+' 時')+
    L.metric('預期返工',L.fmt(rework,1)+' 次','規格越齊返工越少')+
    L.metric('缺的欄位',(5-lines.length+1)+' 個','模型要用猜的補上');
}
L.init(updateLab);
""")

lab(cat="B", slug="hallucination-check", title="幻覺與引用查證",
 blurb="逐句判斷 AI 回答能不能查證，再對答案。",
 goal="練習把 AI 回答拆成一句句可查證的主張，逐句驗證而非整段相信。",
 myth="「有引用格式＝引用是真的」——格式可以生成，來源要真的查得到。",
 teacher="哪一句最像真的、卻查無此事？它用了什麼手法讓你放下戒心？",
 time="15 分鐘", closing="引用要查得到、數字要對得上，格式漂亮不算證據。",
 controls="四句主張各自的「判斷」選單（可查證屬實／查無此事或錯誤）、「查證嚴格度」滑桿（1–5）、「對答案」按鈕",
 body=r"""
<p class="note">AI 回答節錄：「根據 2023 年《自然》期刊的研究（Chen et al., 2023），台灣學生每日使用 AI 的比例達 87.4%。教育部已於 2024 年宣布全國中小學全面導入 AI 助教。研究顯示使用 AI 輔助的學生，數學成績平均提升 23%。另外，知名學者王大明教授指出，AI 將在五年內取代所有教師。」</p>
<div class="controls">
<label class="ctrl"><span>主張 1：《自然》期刊 Chen et al. 2023、比例 87.4%</span>
<select id="c1"><option value="">尚未判斷</option><option value="true">可查證屬實</option><option value="false">查無此事或錯誤</option></select></label>
<label class="ctrl"><span>主張 2：教育部 2024 年宣布全面導入 AI 助教</span>
<select id="c2"><option value="">尚未判斷</option><option value="true">可查證屬實</option><option value="false">查無此事或錯誤</option></select></label>
<label class="ctrl"><span>主張 3：AI 輔助使數學成績平均提升 23%</span>
<select id="c3"><option value="">尚未判斷</option><option value="true">可查證屬實</option><option value="false">查無此事或錯誤</option></select></label>
<label class="ctrl"><span>主張 4：王大明教授說 AI 五年內取代所有教師</span>
<select id="c4"><option value="">尚未判斷</option><option value="true">可查證屬實</option><option value="false">查無此事或錯誤</option></select></label>
<label class="ctrl"><span>查證嚴格度（願意花幾分鐘查） <b id="strictVal"></b></span>
<input type="range" id="strict" min="1" max="5" step="1" value="3" data-unit=" 分鐘"></label>
</div>
<div class="btnrow"><button class="btn" id="reveal" type="button">對答案</button></div>
<div class="out" id="verdict">先逐句判斷，再按「對答案」。提示：精確到小數點的數字、看似完整的引用格式，都是常見的幻覺包裝。</div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
var ANSWERS={c1:'false',c2:'false',c3:'false',c4:'false'};
var EXPLAIN=[
 '主張 1：查無此文。期刊名＋作者＋年份＋小數點數字，是幻覺最愛的完整包裝；去期刊網站搜標題就露餡。',
 '主張 2：查無此宣布。教育部有 AI 相關計畫，但「全國全面導入」這種絕對敘述要查官方新聞稿。',
 '主張 3：無出處的百分比。提升 23% 是跟誰比、測多久、多少人？沒交代的研究數字不能引用。',
 '主張 4：查無此人此言。「知名學者指出」是最廉價的權威包裝，要查得到人、查得到原話才算。'
];
var revealed=false;
function updateLab(){
  var judged=0,correct=0;
  ['c1','c2','c3','c4'].forEach(function(id){
    var val=L.s(id);
    if(val){judged++;if(val===ANSWERS[id])correct++;}
  });
  var strict=L.v('strict');
  var catchRate=1-Math.pow(0.55,strict);
  L.el('metrics').innerHTML=
    L.metric('已判斷',judged+' / 4 句','逐句拆開查')+
    L.metric('判斷正確',revealed?correct+' / 4 句':'按對答案後顯示','四句其實都查無實據')+
    L.metric('投入查證',strict+' 分鐘','估計抓出幻覺機率 '+L.pct(catchRate,0))+
    L.metric('查證原則','查得到才算','格式漂亮不算證據');
  if(revealed){
    L.el('verdict').textContent=EXPLAIN.join('\n')+'\n你答對 '+correct+' / 4 句。';
  }
}
L.el('reveal').addEventListener('click',function(){revealed=true;updateLab();});
L.init(updateLab);
""")

# ============ C 影像、聲音與多模態 ============
lab(cat="C", slug="resolution-recognition", title="解析度與辨識",
 blurb="降解析度、加噪點，看分類信心怎麼掉。",
 goal="理解影像品質如何決定辨識信心，低解析度時模型會自信地認錯。",
 myth="「AI 看圖和人一樣清楚」——它看的是像素統計，糊掉的圖它照樣給答案。",
 teacher="解析度降到多少開始認錯？信心掉到多少時應該拒答、請人重拍？",
 time="10 分鐘", closing="圖糊了就重拍，別讓模型對著馬賽克自信作答。",
 controls="「解析度」滑桿（4–64 像素邊長）、「噪點強度」滑桿（0–100%）、「辨識對象」選單（數字 7／字母 A／愛心）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>辨識對象</span>
<select id="obj"><option value="7">數字 7</option><option value="A">字母 A</option><option value="heart">愛心</option></select></label>
<label class="ctrl"><span>解析度（邊長像素） <b id="resVal"></b></span>
<input type="range" id="res" min="4" max="64" step="1" value="32" data-unit=" px"></label>
<label class="ctrl"><span>噪點強度 <b id="noiseVal"></b></span>
<input type="range" id="noise" min="0" max="100" step="1" value="10" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="360"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">左邊是模型實際看到的像素（放大顯示），右邊長條是分類信心。解析度越低、噪點越強，正確類別信心越低，最後被其他類別超車。</p>
""",
 js=r"""
function drawShape(g,obj,size){
  g.fillStyle='#fff';g.fillRect(0,0,size,size);
  g.fillStyle='#14202e';g.strokeStyle='#14202e';
  if(obj==='heart'){
    g.beginPath();
    var s=size;
    g.moveTo(s*0.5,s*0.85);
    g.bezierCurveTo(s*0.05,s*0.5,s*0.15,s*0.12,s*0.38,s*0.18);
    g.bezierCurveTo(s*0.47,s*0.2,s*0.5,s*0.28,s*0.5,s*0.32);
    g.bezierCurveTo(s*0.5,s*0.28,s*0.53,s*0.2,s*0.62,s*0.18);
    g.bezierCurveTo(s*0.85,s*0.12,s*0.95,s*0.5,s*0.5,s*0.85);
    g.fill();
  }else{
    g.font='bold '+Math.floor(size*0.78)+'px sans-serif';
    g.textAlign='center';g.textBaseline='middle';
    g.fillText(obj,size/2,size/2+size*0.03);
  }
}
function updateLab(){
  var obj=L.s('obj'),res=L.v('res'),noise=L.v('noise')/100;
  var off=document.createElement('canvas');off.width=res;off.height=res;
  var og=off.getContext('2d');drawShape(og,obj,res);
  var img=og.getImageData(0,0,res,res);
  var r=L.rng(99);
  for(var i=0;i<img.data.length;i+=4){
    if(r()<noise*0.55){var val=r()<0.5?0:255;
      img.data[i]=val;img.data[i+1]=val;img.data[i+2]=val;}
  }
  og.putImageData(img,0,0);
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  g.imageSmoothingEnabled=false;
  g.drawImage(off,30,30,300,300);
  g.strokeStyle='#c9d6e0';g.strokeRect(30,30,300,300);
  var snr=Math.log2(res/4)/4*(1-noise*0.85);
  var confTrue=1/(1+Math.exp(-(snr*5-1.6)));
  var labels=obj==='7'?['7','1','9']:obj==='A'?['A','H','4']:['愛心','蘋果','氣球'];
  var rest=(1-confTrue);
  var probs=[confTrue,rest*0.62,rest*0.38];
  g.font='14px sans-serif';g.textAlign='left';
  probs.forEach(function(p,j){
    var y=70+j*80;
    g.fillStyle='#33475c';g.fillText(labels[j],370,y+5);
    g.fillStyle='#e6eef3';g.fillRect(440,y-16,190,26);
    g.fillStyle=j===0?'#0e7c86':'#c2622d';
    g.fillRect(440,y-16,190*p,26);
    g.fillStyle='#14202e';g.fillText(L.pct(p,0),440+190*p+8,y+5);
  });
  var pred=probs.indexOf(Math.max.apply(null,probs));
  L.el('metrics').innerHTML=
    L.metric('模型預測',labels[pred],pred===0?'答對':'認錯了！')+
    L.metric('正確類別信心',L.pct(confTrue),'解析度 '+res+'px、噪點 '+L.fmt(noise*100,0)+'%')+
    L.metric('有效訊號',L.fmt(Math.max(0,snr),2),'訊噪比概念值')+
    L.metric('建議動作',confTrue<0.6?'拒答，請重拍':'可接受','信心低於 60% 應拒答');
}
L.init(updateLab);
""")

lab(cat="C", slug="precision-recall-threshold", title="信心門檻怎麼設",
 blurb="調門檻看 precision 與 recall 的取捨曲線。",
 goal="用門檻同時算出 precision、recall、F1，理解兩者此消彼長。",
 myth="「準確率一個數字就夠」——門檻一動，誤報與漏報就換邊站。",
 teacher="抓垃圾信與抓癌症篩檢，門檻各該偏哪邊？為什麼？",
 time="15 分鐘", closing="門檻是價值選擇：你比較怕誤報，還是比較怕漏掉？",
 controls="「信心門檻」滑桿（0.05–0.95）、「陽性盛行率」滑桿（1–50%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>信心門檻 <b id="thrVal"></b></span>
<input type="range" id="thr" min="0.05" max="0.95" step="0.01" value="0.5"></label>
<label class="ctrl"><span>陽性盛行率 <b id="prevVal"></b></span>
<input type="range" id="prev" min="1" max="50" step="1" value="10" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">模型給每個案例一個 0–1 分數：陽性案例分數平均 0.72、陰性平均 0.30（常態分布）。分數≥門檻判陽性。曲線是所有門檻下的 precision（青）與 recall（橘），紅虛線是你選的門檻，以 10,000 個案例計。</p>
""",
 js=r"""
function rates(thr,prev){
  var recall=1-L.cdf((thr-0.72)/0.16);
  var fpr=1-L.cdf((thr-0.30)/0.16);
  var tp=10000*prev*recall,fp=10000*(1-prev)*fpr;
  var fn=10000*prev*(1-recall),tn=10000*(1-prev)*(1-fpr);
  var precision=(tp+fp)>0?tp/(tp+fp):1;
  var f1=(precision+recall)>0?2*precision*recall/(precision+recall):0;
  return {recall:recall,fpr:fpr,tp:tp,fp:fp,fn:fn,tn:tn,precision:precision,f1:f1};
}
function updateLab(){
  var thr=L.v('thr'),prev=L.v('prev')/100;
  var pCurve=[],rCurve=[];
  for(var t=0.02;t<=0.98;t+=0.02){
    var rr=rates(t,prev);
    pCurve.push([t*100,rr.precision*100]);
    rCurve.push([t*100,rr.recall*100]);
  }
  L.lines('viz',[
    {pts:pCurve,color:'#0e7c86',label:'Precision',lx:0,ly:0},
    {pts:rCurve,color:'#c2622d',label:'Recall',lx:100,ly:0}
  ],{xmax:100,ymax:100,markerX:thr*100,xlabel:'信心門檻（×100）',ydec:0});
  var r=rates(thr,prev);
  L.el('metrics').innerHTML=
    L.metric('Precision',L.pct(r.precision),'判陽性中真的陽性比例')+
    L.metric('Recall',L.pct(r.recall),'真陽性被抓到的比例')+
    L.metric('F1 分數',L.fmt(r.f1,3),'兩者的調和平均')+
    L.metric('誤報 / 漏報',Math.round(r.fp)+' / '+Math.round(r.fn),'每 10,000 案例');
}
L.init(updateLab);
""")

lab(cat="C", slug="speech-noise", title="語音辨識與噪音",
 blurb="調環境噪音與語速，看辨識錯誤長什麼樣。",
 goal="理解辨識錯誤來自訊號品質（噪音、語速、口音），不是模型「不夠聰明」。",
 myth="「聽錯是因為不夠聰明」——訊號被噪音蓋掉，再聰明也聽不見。",
 teacher="教室裡要讓語音辨識可用，先改善麥克風位置還是換更強的模型？",
 time="10 分鐘", closing="先把聲音錄清楚，再怪模型聽不懂。",
 controls="「環境噪音」滑桿（30–90 分貝）、「語速」滑桿（0.7–1.8 倍）、「麥克風距離」滑桿（0.2–5 公尺）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>環境噪音 <b id="dbVal"></b></span>
<input type="range" id="db" min="30" max="90" step="1" value="45" data-unit=" dB"></label>
<label class="ctrl"><span>語速 <b id="rateVal"></b></span>
<input type="range" id="rate" min="0.7" max="1.8" step="0.05" value="1" data-unit=" 倍"></label>
<label class="ctrl"><span>麥克風距離 <b id="distVal"></b></span>
<input type="range" id="dist" min="0.2" max="5" step="0.1" value="0.5" data-unit=" 公尺"></label>
</div>
<div class="out" id="transcript"></div>
<div class="metrics" id="metrics"></div>
<p class="note">原句：「明天下午三點，我們在圖書館討論機器人專題，記得帶筆記型電腦。」每個詞依訊噪比與語速有出錯機率，錯法是換成發音相近的詞——這正是真實辨識錯誤的長相。</p>
""",
 js=r"""
var WORDS=['明天','下午','三點','我們','在','圖書館','討論','機器人','專題','記得','帶','筆記型電腦'];
var CONFUSE={'明天':'棉田','下午':'蝦午','三點':'閃電','我們':'我悶','在':'再','圖書館':'圖書管','討論':'桃論','機器人':'機器忍','專題':'磚題','記得':'記的','帶':'袋','筆記型電腦':'筆記型電惱'};
function updateLab(){
  var db=L.v('db'),rate=L.v('rate'),dist=L.v('dist');
  var voiceDb=65-20*Math.log10(Math.max(dist,0.2)/0.3);
  var snr=voiceDb-db;
  var pErr=1/(1+Math.exp((snr-2)/5));
  pErr=Math.min(0.92,pErr*(0.75+0.45*Math.abs(rate-1)*1.6)+(rate>1.4?0.08:0));
  var r=L.rng(2024),errors=0;
  var out=WORDS.map(function(w){
    if(r()<pErr){errors++;return '【'+CONFUSE[w]+'】';}
    return w;
  }).join('');
  L.el('transcript').textContent='辨識結果：'+out+'。';
  L.el('metrics').innerHTML=
    L.metric('訊噪比 SNR',L.fmt(snr,1)+' dB','人聲 '+L.fmt(voiceDb,0)+' dB − 環境 '+db+' dB')+
    L.metric('字錯誤率 WER',L.pct(errors/WORDS.length,0),errors+' / '+WORDS.length+' 個詞出錯')+
    L.metric('單詞出錯機率',L.pct(pErr,0),'噪音與語速共同決定')+
    L.metric('最有效改善',dist>1.5?'麥克風靠近一點':(db>65?'降低環境噪音':'放慢語速'),'先改善訊號，再換模型');
}
L.init(updateLab);
""")

lab(cat="C", slug="ocr-degradation", title="OCR 與手寫",
 blurb="歪斜、塗改、連筆，看文字辨識崩到哪裡。",
 goal="理解掃描品質（歪斜、塗改、連筆）如何決定 OCR 準確率。",
 myth="「掃描＝數位化完成」——掃進去的是圖片，辨識品質要另外驗收。",
 teacher="考卷手寫答案用 OCR 批改，哪些欄位可以自動、哪些必須人工看？",
 time="10 分鐘", closing="數位化不是掃描那一下，是辨識結果能不能用。",
 controls="「歪斜角度」滑桿（0–25 度）、「塗改程度」滑桿（0–100%）、「連筆程度」滑桿（0–100%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>歪斜角度 <b id="skewVal"></b></span>
<input type="range" id="skew" min="0" max="25" step="0.5" value="3" data-unit=" 度"></label>
<label class="ctrl"><span>塗改程度 <b id="smudgeVal"></b></span>
<input type="range" id="smudge" min="0" max="100" step="1" value="10" data-unit="%"></label>
<label class="ctrl"><span>連筆程度 <b id="cursiveVal"></b></span>
<input type="range" id="cursive" min="0" max="100" step="1" value="20" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="280"></canvas>
<div class="out" id="ocrOut"></div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
var TEXT='機器人專題報告：我們用超音波感測器量測距離，誤差小於兩公分。';
var LOOKALIKE={'機':'磯','器':'嚣','人':'入','專':'磚','題':'顥','報':'抱','告':'吿','我':'找','們':'門','用':'甩','超':'趙','音':'意','波':'坡','感':'咸','測':'側','距':'矩','離':'籬','誤':'悞','差':'羞','小':'少','於':'于','兩':'雨','公':'八','分':'份','：':'；','，':'、','。':'．'};
function updateLab(){
  var skew=L.v('skew'),smudge=L.v('smudge')/100,cursive=L.v('cursive')/100;
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  g.save();g.translate(c.width/2,c.height/2);g.rotate(skew*Math.PI/180);
  g.font='30px "Noto Sans TC",sans-serif';g.fillStyle='#14202e';g.textAlign='center';
  g.fillText(TEXT.slice(0,16),0,-16);
  g.fillText(TEXT.slice(16),0,30);
  var r=L.rng(5);
  g.strokeStyle='rgba(20,32,46,0.75)';g.lineWidth=2;
  var strokes=Math.round(smudge*26);
  for(var i=0;i<strokes;i++){
    var x=-300+r()*600,y=-44+r()*96;
    g.beginPath();g.moveTo(x,y);g.lineTo(x+18+r()*36,y+(r()-0.5)*10);g.stroke();
  }
  if(cursive>0.05){
    g.strokeStyle='rgba(20,32,46,'+(cursive*0.5)+')';g.lineWidth=1.6;
    g.beginPath();
    for(var x2=-300;x2<=300;x2+=8){
      var y2=52+Math.sin(x2/26)*7*cursive*2;
      if(x2===-300)g.moveTo(x2,y2);else g.lineTo(x2,y2);
    }
    g.stroke();
  }
  g.restore();
  var pErr=Math.min(0.9,0.012+skew*0.011+smudge*0.34+cursive*0.30+skew*smudge*0.012);
  var r2=L.rng(77),errors=0;
  var out=TEXT.split('').map(function(ch){
    if(LOOKALIKE[ch]&&r2()<pErr){errors++;return LOOKALIKE[ch];}
    return ch;
  }).join('');
  L.el('ocrOut').textContent='OCR 結果：'+out;
  L.el('metrics').innerHTML=
    L.metric('字元準確率',L.pct(1-errors/TEXT.length),'錯 '+errors+' / '+TEXT.length+' 字')+
    L.metric('單字出錯機率',L.pct(pErr,0),'歪斜、塗改、連筆疊加')+
    L.metric('可用程度',pErr<0.06?'可直接用':(pErr<0.2?'需人工校對':'重掃或重寫'),'依錯誤率分級')+
    L.metric('最大殺手',smudge*0.34>cursive*0.30&&smudge*0.34>skew*0.011?'塗改':(cursive*0.30>skew*0.011?'連筆':'歪斜'),'先修影響最大的');
}
L.init(updateLab);
""")

lab(cat="C", slug="deepfake-verification", title="深偽查證流程",
 blurb="不看破綻，走來源查證步驟更新可信度。",
 goal="學會用來源、反搜、脈絡、交叉報導查證影音，而不是盯著畫面找破綻。",
 myth="「看畫面破綻就能判定真假」——生成品質進步比肉眼快，流程查證才可靠。",
 teacher="四個步驟裡，哪一步最能一刀定案？為什麼不能只看畫面？",
 time="15 分鐘", closing="查來源、查脈絡、查交叉報導——流程比眼力可靠。",
 controls="「情境」選單（3 種）、四個查證步驟勾選（查原始來源／反向搜尋／查時間脈絡／查交叉報導）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>情境</span>
<select id="scenario">
<option value="0">名人「宣布參選」的 15 秒影片，帳號剛註冊</option>
<option value="1">校長「取消期末考」的錄音，在家長群組瘋傳</option>
<option value="2">災區「橋樑斷裂」照片，被多家媒體引用</option>
</select></label>
</div>
<label class="check"><input type="checkbox" id="sSource"> 查原始來源：誰最先發布？帳號歷史正常嗎？</label>
<label class="check"><input type="checkbox" id="sReverse"> 反向搜尋：這段影音以前出現過嗎？</label>
<label class="check"><input type="checkbox" id="sContext"> 查時間脈絡：時間、地點、天氣對得上嗎？</label>
<label class="check"><input type="checkbox" id="sCross"> 查交叉報導：其他獨立來源有報嗎？</label>
<canvas class="viz" id="viz" width="680" height="230" style="margin-top:1rem"></canvas>
<div class="out" id="finding"></div>
<div class="metrics" id="metrics"></div>
<p class="note">可信度用 log-odds 更新：每完成一步查證，依該步查到的證據強度調整判斷。沒查之前，可信度只是先驗猜測。</p>
""",
 js=r"""
var SCEN=[
 {prior:0.35,steps:{sSource:[-2.2,'原始來源是註冊 2 天的新帳號，無任何歷史貼文。'],
   sReverse:[-1.6,'反搜發現同一段畫面去年就出現過，是舊影片換配音。'],
   sContext:[-1.1,'背景招牌是已拆除的舊建築，時間對不上。'],
   sCross:[-1.4,'沒有任何一家媒體或本人帳號證實。']}},
 {prior:0.45,steps:{sSource:[-0.9,'最先發布者是匿名帳號，非學校官方管道。'],
   sReverse:[0.4,'反搜查無舊檔，聲音特徵與校長公開演講接近。'],
   sContext:[-1.8,'錄音提到「下週一」但當天是國定假日，脈絡矛盾。'],
   sCross:[-1.5,'學校官網與公告系統都沒有這項決定。']}},
 {prior:0.55,steps:{sSource:[1.5,'原始來源是地方記者帳號，有多年災情報導紀錄。'],
   sReverse:[0.8,'反搜無舊圖，照片 EXIF 時間與事件吻合。'],
   sContext:[1.2,'橋名、河流水位與氣象資料互相吻合。'],
   sCross:[1.7,'三家獨立媒體與消防單位都已證實。']}}
];
function updateLab(){
  var sc=SCEN[parseInt(L.s('scenario'),10)];
  var logOdds=Math.log(sc.prior/(1-sc.prior));
  var findings=[],done=0;
  ['sSource','sReverse','sContext','sCross'].forEach(function(id){
    if(L.chk(id)){done++;logOdds+=sc.steps[id][0];findings.push('• '+sc.steps[id][1]);}
  });
  var cred=1/(1+Math.exp(-logOdds));
  L.bars('viz',[
    {label:'查證前可信度（先驗）',value:sc.prior*100,max:100,color:'#8aa5b8',text:L.pct(sc.prior,0)},
    {label:'查證後可信度',value:cred*100,max:100,color:cred>0.6?'#3d7a3a':(cred<0.3?'#b03a5b':'#c2622d'),text:L.pct(cred,0)}
  ]);
  L.el('finding').textContent=findings.length?findings.join('\n'):'尚未查證：目前的可信度只是先驗猜測，勾選左邊步驟開始查。';
  L.el('metrics').innerHTML=
    L.metric('已完成步驟',done+' / 4','四步走完再下結論')+
    L.metric('目前可信度',L.pct(cred,0),cred>0.75?'傾向為真':(cred<0.25?'傾向為假':'證據不足，勿轉傳'))+
    L.metric('建議動作',done<4?'繼續查證':(cred>0.75?'可引用並註明來源':'不要轉傳，並提醒他人'),'流程未走完不轉傳')+
    L.metric('查證原則','來源與脈絡','不靠肉眼找破綻');
}
L.init(updateLab);
""")

lab(cat="C", slug="recommender-bubble", title="推薦系統怎麼推你",
 blurb="餵它按讚與停留，看同溫層怎麼形成。",
 goal="理解推薦系統依互動訊號更新偏好，內容多樣性如何被一步步吃掉。",
 myth="「推薦＝我喜歡的全部」——它推的是「你會停下來看的」，不是「你需要的」。",
 teacher="停留時間算喜歡嗎？生氣地看完一支影片，系統學到什麼？",
 time="12 分鐘", closing="你餵什麼訊號，它就長成什麼形狀——同溫層是互動養出來的。",
 controls="「最常點的類別」選單（5 類）、「互動輪數」滑桿（0–40 輪）、「探索比例」滑桿（0–50%，平台硬塞新類別的比例）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>你最常點的類別</span>
<select id="fav">
<option value="0">科技</option><option value="1">美食</option><option value="2">運動</option>
<option value="3">娛樂八卦</option><option value="4">國際新聞</option>
</select></label>
<label class="ctrl"><span>互動輪數 <b id="roundsVal"></b></span>
<input type="range" id="rounds" min="0" max="40" step="1" value="10" data-unit=" 輪"></label>
<label class="ctrl"><span>平台探索比例 <b id="exploreVal"></b></span>
<input type="range" id="explore" min="0" max="50" step="1" value="10" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="300"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">每輪你點了最愛類別，系統就把該類別權重乘上 1.35 並重新正規化；探索比例是平台保留給其他類別的曝光下限。</p>
""",
 js=r"""
var CATS5=['科技','美食','運動','娛樂八卦','國際新聞'];
var COLORS5=['#1d6fb8','#c2622d','#3d7a3a','#b03a5b','#7a5ea8'];
function updateLab(){
  var fav=parseInt(L.s('fav'),10),rounds=L.v('rounds'),explore=L.v('explore')/100;
  var w=[0.2,0.2,0.2,0.2,0.2];
  for(var t=0;t<rounds;t++){
    w[fav]*=1.35;
    var sum=w.reduce(function(a,b){return a+b;},0);
    w=w.map(function(x){return x/sum;});
    w=w.map(function(x,i){return x*(1-explore)+explore/5;});
  }
  var items=CATS5.map(function(name,i){
    return {label:name,value:w[i]*100,max:100,color:COLORS5[i],text:L.pct(w[i],0)};
  });
  L.bars('viz',items);
  var entropy=-w.reduce(function(a,p){return a+p*Math.log2(p);},0);
  var maxEntropy=Math.log2(5);
  L.el('metrics').innerHTML=
    L.metric('最愛類別佔比',L.pct(w[fav],0),CATS5[fav]+' 佔據動態牆')+
    L.metric('內容多樣性',L.pct(entropy/maxEntropy,0),'熵 '+L.fmt(entropy,2)+' / '+L.fmt(maxEntropy,2)+' bits')+
    L.metric('其他類別總曝光',L.pct(1-w[fav],0),'探索比例下限 '+L.fmt(explore*100,0)+'%')+
    L.metric('同溫層程度',w[fav]>0.7?'嚴重':(w[fav]>0.45?'形成中':'尚健康'),'互動 '+rounds+' 輪後');
}
L.init(updateLab);
""")

# ============ D 判斷與查證 ============
lab(cat="D", slug="headline-spin", title="標題殺人法",
 blurb="同一事件，煽動手法開多強，點閱與信任怎麼變。",
 goal="拆解標題的煽動手法（誇大、省略、情緒詞），並量化它對點閱與信任的影響。",
 myth="「標題＝內容」——標題是廣告，內容才是產品，兩者可以差很遠。",
 teacher="哪一種手法最能騙點閱、又最傷信任？看到這種標題該先做什麼？",
 time="10 分鐘", closing="先讀內文再轉傳——標題負責吸引你，不負責告訴你真相。",
 controls="「誇大程度」滑桿（0–100%）、「省略關鍵脈絡」滑桿（0–100%）、「情緒詞強度」滑桿（0–100%）",
 body=r"""
<p class="note">事件事實：市政府宣布，明年起公車票價由 15 元調整為 16 元，學生票維持 12 元不變，六年來首次調整。</p>
<div class="controls">
<label class="ctrl"><span>誇大程度 <b id="exaggVal"></b></span>
<input type="range" id="exagg" min="0" max="100" step="1" value="40" data-unit="%"></label>
<label class="ctrl"><span>省略關鍵脈絡 <b id="omitVal"></b></span>
<input type="range" id="omit" min="0" max="100" step="1" value="40" data-unit="%"></label>
<label class="ctrl"><span>情緒詞強度 <b id="emoVal"></b></span>
<input type="range" id="emo" min="0" max="100" step="1" value="40" data-unit="%"></label>
</div>
<div class="out" id="headline"></div>
<canvas class="viz" id="viz" width="680" height="260" style="margin-top:.8rem"></canvas>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
function updateLab(){
  var ex=L.v('exagg')/100,om=L.v('omit')/100,em=L.v('emo')/100;
  var title;
  if(ex<0.25&&om<0.25&&em<0.25)title='公車票價明年調漲 1 元，學生票維持 12 元';
  else{
    var parts=[];
    if(em>0.6)parts.push('怒！');else if(em>0.3)parts.push('注意！');
    parts.push(ex>0.6?'票價暴漲、荷包大失血':(ex>0.3?'公車票價大漲':'公車票價調漲'));
    if(om>0.6)parts.push('，通勤族崩潰');
    else if(om>0.3)parts.push('，學生族群也受影響？');
    if(em>0.75)parts.push(' 網友全炸鍋');
    title=parts.join('');
  }
  var ctr=0.02+0.16*(0.45*ex+0.3*em+0.25*om);
  var trust=Math.max(0.05,0.92-0.75*(0.4*ex+0.35*om+0.25*em));
  var informed=trust*(1-om*0.8);
  L.el('headline').textContent='生成的標題：「'+title+'」';
  L.bars('viz',[
    {label:'點閱率 CTR',value:ctr*100,max:25,color:'#c2622d',text:L.pct(ctr,1)},
    {label:'讀者信任度',value:trust*100,max:100,color:'#0e7c86',text:L.pct(trust,0)},
    {label:'讀完真正理解事實',value:informed*100,max:100,color:'#0d2b45',text:L.pct(informed,0)}
  ]);
  L.el('metrics').innerHTML=
    L.metric('點閱率',L.pct(ctr,1),'煽動越強點越多')+
    L.metric('信任度',L.pct(trust,0),'長期資產被消耗')+
    L.metric('理解事實比例',L.pct(informed,0),'省略脈絡傷害最大')+
    L.metric('與事實距離',L.fmt((ex+om+em)/3*100,0)+' / 100','三種手法平均強度');
}
L.init(updateLab);
""")

lab(cat="D", slug="chart-deception", title="圖表怎麼騙人",
 blurb="截斷座標軸、挑時間窗，看同一組數據變多大。",
 goal="看懂截斷 y 軸與挑選時間窗如何放大或縮小變化幅度。",
 myth="「有圖有真相」——圖是真的，軸的起點可以讓你感覺完全不同。",
 teacher="兩張圖數據相同，為什麼感覺差這麼多？看圖先看哪三個地方？",
 time="12 分鐘", closing="看圖先看座標軸起點、時間範圍與單位，再看趨勢。",
 controls="「y 軸起點」滑桿（0–95）、「時間窗」選單（全年／只看成長段／只看衰退段）、「顯示真實比例」勾選",
 body=r"""
<div class="controls">
<label class="ctrl"><span>y 軸起點 <b id="y0Val"></b></span>
<input type="range" id="y0" min="0" max="95" step="1" value="0"></label>
<label class="ctrl"><span>時間窗</span>
<select id="window">
<option value="all">全年（1–12 月）</option>
<option value="up">只看成長段（4–9 月）</option>
<option value="down">只看衰退段（9–12 月）</option>
</select></label>
<label class="check"><input type="checkbox" id="honest"> 同時顯示真實比例（y 軸從 0 開始的對照圖）</label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">某產品月營收（萬元）：年初 100，年中升到 118，年底回到 104。同一組數據，換軸起點與時間窗，故事完全不同。</p>
""",
 js=r"""
var DATA=[100,102,101,104,108,112,115,117,118,112,107,104];
function updateLab(){
  var y0=L.v('y0'),win=L.s('window'),honest=L.chk('honest');
  var slice=win==='all'?DATA:(win==='up'?DATA.slice(3,9):DATA.slice(8,12));
  var labels=win==='all'?[1,2,3,4,5,6,7,8,9,10,11,12]:(win==='up'?[4,5,6,7,8,9]:[9,10,11,12]);
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  function drawBars(x0,yBase,w,h,base,title){
    var max=120;
    g.fillStyle='#33475c';g.font='13px sans-serif';g.textAlign='left';
    g.fillText(title,x0,yBase-h-10);
    var bw=w/slice.length;
    slice.forEach(function(val,i){
      var bh=h*(val-base)/(max-base);
      g.fillStyle='#c2622d';
      g.fillRect(x0+i*bw+3,yBase-bh,bw-6,bh);
      g.fillStyle='#5a6b7c';g.textAlign='center';
      g.fillText(labels[i]+'月',x0+i*bw+bw/2,yBase+16);
    });
    g.strokeStyle='#c9d6e0';g.beginPath();g.moveTo(x0,yBase);g.lineTo(x0+w,yBase);g.stroke();
    g.fillStyle='#5a6b7c';g.textAlign='left';
    g.fillText('軸起點 '+base,x0,yBase+34);
  }
  if(honest){
    drawBars(30,320,300,240,y0,'你調整的圖');
    drawBars(370,320,280,240,0,'真實比例對照');
  }else{
    drawBars(60,320,560,260,y0,'營收（萬元）');
  }
  var first=slice[0],last=slice[slice.length-1];
  var actual=(last-first)/first;
  var perceived=((last-y0)-(first-y0))/Math.max(1,(first-y0));
  L.el('metrics').innerHTML=
    L.metric('真實變化',L.fmt(actual*100,1)+'%',first+' → '+last+' 萬元')+
    L.metric('視覺感受變化',L.fmt(perceived*100,0)+'%','長條高度差給的感覺')+
    L.metric('放大倍率',actual!==0?L.fmt(Math.abs(perceived/actual),1)+' 倍':'—','截斷軸的魔術')+
    L.metric('時間窗',win==='all'?'全年':(win==='up'?'只看成長段':'只看衰退段'),'挑窗等於挑故事');
}
L.init(updateLab);
""")

lab(cat="D", slug="correlation-causation", title="相關不等於因果",
 blurb="冰淇淋與溺水一起變，找出背後的混雜變因。",
 goal="用真實計算的相關係數看懂：兩件事一起變，可能是第三個因素在推動。",
 myth="「一起變＝一個造成另一個」——混雜變因可以製造完美的假相關。",
 teacher="控制氣溫之後，冰淇淋與溺水的相關還剩多少？這說明什麼？",
 time="15 分鐘", closing="先找共同原因，再談因果——相關只是起點，不是結論。",
 controls="「氣溫影響強度」滑桿（0–100%）、「資料天數」滑桿（30–365 天）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>氣溫對兩者的影響強度 <b id="confVal"></b></span>
<input type="range" id="conf" min="0" max="100" step="1" value="80" data-unit="%"></label>
<label class="ctrl"><span>資料天數 <b id="daysVal"></b></span>
<input type="range" id="days" min="30" max="365" step="5" value="180" data-unit=" 天"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">每點是一天：橫軸冰淇淋銷量、縱軸溺水人數。兩者都由氣溫推動、彼此沒有因果。相關係數是真的從生成資料算出來的；「控制氣溫後」是把氣溫解釋掉之後的偏相關。</p>
""",
 js=r"""
function corr(xs,ys){
  var n=xs.length,mx=xs.reduce(function(a,b){return a+b;},0)/n,
      my=ys.reduce(function(a,b){return a+b;},0)/n;
  var num=0,dx=0,dy=0;
  for(var i=0;i<n;i++){num+=(xs[i]-mx)*(ys[i]-my);dx+=(xs[i]-mx)*(xs[i]-mx);dy+=(ys[i]-my)*(ys[i]-my);}
  return num/Math.sqrt(dx*dy);
}
function residuals(xs,zs){
  var n=xs.length,mx=xs.reduce(function(a,b){return a+b;},0)/n,
      mz=zs.reduce(function(a,b){return a+b;},0)/n;
  var num=0,den=0;
  for(var i=0;i<n;i++){num+=(xs[i]-mx)*(zs[i]-mz);den+=(zs[i]-mz)*(zs[i]-mz);}
  var slope=num/den;
  return xs.map(function(x,i){return x-(mx+slope*(zs[i]-mz));});
}
function updateLab(){
  var conf=L.v('conf')/100,days=L.v('days');
  var r=L.rng(31),temp=[],ice=[],drown=[];
  for(var i=0;i<days;i++){
    var t=L.gauss(r);
    temp.push(t);
    ice.push(conf*2.2*t+L.gauss(r)*0.9);
    drown.push(conf*2.0*t+L.gauss(r)*0.9);
  }
  var rRaw=corr(ice,drown);
  var rPartial=corr(residuals(ice,temp),residuals(drown,temp));
  var pts=ice.map(function(x,i){
    return {x:(x+6)/12,y:(drown[i]+6)/12,c:'#c2622d',a:0.65,r:4};
  });
  L.scatter('viz',pts,{xlabel:'冰淇淋銷量 →',ylabel:'溺水人數 →'});
  L.el('metrics').innerHTML=
    L.metric('原始相關係數 r',L.fmt(rRaw,2),Math.abs(rRaw)>0.6?'看起來強烈相關！':'相關不強')+
    L.metric('控制氣溫後偏相關',L.fmt(rPartial,2),'接近 0＝假相關')+
    L.metric('混雜變因','氣溫','同時推動兩者')+
    L.metric('正確結論','禁冰淇淋救不了溺水','要防溺水是管水域安全');
}
L.init(updateLab);
""")

lab(cat="D", slug="bayes-base-rate", title="檢測陽性≠真的有病",
 blurb="調盛行率與準確率，用貝氏定理算真陽性機率。",
 goal="用貝氏定理算出：陽性結果中真正有病的比例，取決於盛行率。",
 myth="「99% 準確＝陽性幾乎確定」——盛行率低時，多數陽性其實是誤報。",
 teacher="盛行率 0.1% 時陽性可信嗎？醫生為什麼還要安排複檢？",
 time="15 分鐘", closing="先問盛行率，再解讀檢測結果——這是貝氏定理的日常版。",
 controls="「盛行率」滑桿（0.1–20%）、「敏感度（真陽性率）」滑桿（80–99.9%）、「特異度（真陰性率）」滑桿（80–99.9%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>盛行率 <b id="prevVal"></b></span>
<input type="range" id="prev" min="0.1" max="20" step="0.1" value="1" data-unit="%"></label>
<label class="ctrl"><span>敏感度（有病測出陽性） <b id="sensVal"></b></span>
<input type="range" id="sens" min="80" max="99.9" step="0.1" value="99" data-unit="%"></label>
<label class="ctrl"><span>特異度（沒病測出陰性） <b id="specVal"></b></span>
<input type="range" id="spec" min="80" max="99.9" step="0.1" value="99" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="260"></canvas>
<div class="out" id="table"></div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
function updateLab(){
  var prev=L.v('prev')/100,sens=L.v('sens')/100,spec=L.v('spec')/100;
  var N=100000;
  var sick=N*prev,healthy=N-sick;
  var tp=sick*sens,fn=sick-tp,fp=healthy*(1-spec),tn=healthy-fp;
  var ppv=tp/(tp+fp);
  var npv=tn/(tn+fn);
  L.bars('viz',[
    {label:'陽性中真的有病',value:ppv*100,max:100,color:'#b03a5b',text:L.pct(ppv)},
    {label:'陰性中真的沒病',value:npv*100,max:100,color:'#0e7c86',text:L.pct(npv,2)},
    {label:'檢測標示準確率',value:(sens+spec)/2*100,max:100,color:'#8aa5b8',text:L.pct((sens+spec)/2)}
  ]);
  L.el('table').textContent='每 100,000 人：真的有病 '+Math.round(sick).toLocaleString()+' 人（測出陽性 '+Math.round(tp).toLocaleString()+'、漏掉 '+Math.round(fn).toLocaleString()+'）；沒病 '+Math.round(healthy).toLocaleString()+' 人（誤報陽性 '+Math.round(fp).toLocaleString()+'）。\n陽性總數 '+Math.round(tp+fp).toLocaleString()+' 人，其中真的有病只有 '+L.pct(ppv)+'。';
  L.el('metrics').innerHTML=
    L.metric('陽性預測值 PPV',L.pct(ppv),'貝氏定理：sens×prev / 全部陽性')+
    L.metric('陰性預測值 NPV',L.pct(npv,2),'陰性通常很可信')+
    L.metric('誤報人數',Math.round(fp).toLocaleString(),'每 100,000 人')+
    L.metric('關鍵變數','盛行率','盛行率越低，陽性越不可信');
}
L.init(updateLab);
""")

lab(cat="D", slug="search-ranking", title="搜尋結果排序",
 blurb="調廣告、SEO、相關性權重，看誰排第一頁。",
 goal="理解搜尋排名是多訊號加權的結果，第一名不等於最可信。",
 myth="「第一名＝最可信」——廣告出價與 SEO 技巧也能把排名推上去。",
 teacher="把相關性權重拉滿，第一名換人了嗎？現實平台會這樣設嗎？為什麼？",
 time="12 分鐘", closing="排名是商業與演算法的混合物，可信度要自己另外判斷。",
 controls="「廣告出價權重」滑桿（0–100%）、「SEO 技巧權重」滑桿（0–100%）、「內容相關性權重」滑桿（0–100%）、「個人化權重」滑桿（0–100%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>廣告出價權重 <b id="wAdVal"></b></span>
<input type="range" id="wAd" min="0" max="100" step="1" value="35" data-unit="%"></label>
<label class="ctrl"><span>SEO 技巧權重 <b id="wSeoVal"></b></span>
<input type="range" id="wSeo" min="0" max="100" step="1" value="30" data-unit="%"></label>
<label class="ctrl"><span>內容相關性權重 <b id="wRelVal"></b></span>
<input type="range" id="wRel" min="0" max="100" step="1" value="25" data-unit="%"></label>
<label class="ctrl"><span>個人化權重 <b id="wPerVal"></b></span>
<input type="range" id="wPer" min="0" max="100" step="1" value="10" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="340"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">搜尋「感冒怎麼辦」的六個候選網站，各有廣告出價、SEO、相關性、個人化分數（括號內是內容可信度）。排名分數＝四權重加權，看誰被推上第一名。</p>
""",
 js=r"""
var SITES=[
 {name:'藥廠贊助衛教頁',ad:95,seo:70,rel:55,per:40,trust:45},
 {name:'內容農場彙整文',ad:30,seo:98,rel:48,per:65,trust:25},
 {name:'醫院官方衛教',ad:5,seo:45,rel:96,per:30,trust:95},
 {name:'網紅經驗分享',ad:45,seo:80,rel:60,per:92,trust:40},
 {name:'政府疾管署',ad:0,seo:55,rel:92,per:25,trust:97},
 {name:'電商保健食品頁',ad:88,seo:75,rel:38,per:55,trust:30}
];
function updateLab(){
  var w=[L.v('wAd'),L.v('wSeo'),L.v('wRel'),L.v('wPer')];
  var sum=Math.max(1,w.reduce(function(a,b){return a+b;},0));
  w=w.map(function(x){return x/sum;});
  var scored=SITES.map(function(s){
    return {name:s.name,trust:s.trust,
      score:w[0]*s.ad+w[1]*s.seo+w[2]*s.rel+w[3]*s.per};
  }).sort(function(a,b){return b.score-a.score;});
  var items=scored.map(function(s,i){
    return {label:(i+1)+'. '+s.name,value:s.score,max:100,
      color:i===0?'#c2622d':'#1d6fb8',
      text:L.fmt(s.score,0)+' 分（可信度 '+s.trust+'）'};
  });
  L.bars('viz',items);
  var topTrust=scored.slice().sort(function(a,b){return b.trust-a.trust;})[0];
  L.el('metrics').innerHTML=
    L.metric('第一名',scored[0].name,'可信度 '+scored[0].trust+' / 100')+
    L.metric('最可信的站',topTrust.name,'排在第 '+(scored.indexOf(topTrust)+1)+' 名')+
    L.metric('相關性實際權重',L.pct(w[2],0),'四權重正規化後')+
    L.metric('判讀原則','看來源，不看名次','廣告與 SEO 都能買排名');
}
L.init(updateLab);
""")

lab(cat="D", slug="mean-median", title="平均數的陷阱",
 blurb="拉高極端值，看平均與中位數怎麼分岔。",
 goal="理解平均數被極端值拉走、中位數代表典型值的差別。",
 myth="「平均＝典型」——少數極端值就能把平均拉到沒人達到的位置。",
 teacher="薪資新聞該報平均還是中位數？什麼情況下平均反而比較誠實？",
 time="10 分鐘", closing="問清楚是平均還是中位數，再決定要不要羨慕那個數字。",
 controls="「最高薪倍數」滑桿（1–50 倍）、「員工數」滑桿（11–201 人，奇數）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>老闆薪資是員工的幾倍 <b id="multVal"></b></span>
<input type="range" id="mult" min="1" max="50" step="1" value="10" data-unit=" 倍"></label>
<label class="ctrl"><span>員工數 <b id="nVal"></b></span>
<input type="range" id="n" min="11" max="201" step="2" value="51" data-unit=" 人"></label>
</div>
<canvas class="viz" id="viz" width="680" height="360"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">員工月薪約 4 萬上下（常態分布），老闆一人薪資是員工中位數的數倍。紅線＝平均、青線＝中位數。拉高倍數，看平均怎麼飛走、中位數怎麼不動。</p>
""",
 js=r"""
function updateLab(){
  var mult=L.v('mult'),n=L.v('n');
  var r=L.rng(8),salaries=[];
  for(var i=0;i<n-1;i++)salaries.push(Math.max(2.6,4+L.gauss(r)*0.55));
  var sorted=salaries.slice().sort(function(a,b){return a-b;});
  var medianEmp=sorted[Math.floor(sorted.length/2)];
  salaries.push(medianEmp*mult);
  var all=salaries.slice().sort(function(a,b){return a-b;});
  var mean=all.reduce(function(a,b){return a+b;},0)/all.length;
  var median=all[Math.floor(all.length/2)];
  var belowMean=all.filter(function(s){return s<mean;}).length/all.length;
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  var maxX=Math.max(8,medianEmp*mult*1.05);
  var bins=28,counts=new Array(bins).fill(0);
  all.forEach(function(s){
    var idx=Math.min(bins-1,Math.floor(s/maxX*bins));counts[idx]++;
  });
  var maxC=Math.max.apply(null,counts);
  var Lm=46,W=c.width-Lm-20,H=270;
  counts.forEach(function(cnt,i){
    var bw=W/bins,bh=H*cnt/maxC;
    g.fillStyle='#1d6fb8';
    g.fillRect(Lm+i*bw+1,30+H-bh,bw-2,bh);
  });
  function vline(x,color,label){
    var px=Lm+W*x/maxX;
    g.strokeStyle=color;g.lineWidth=2.5;
    g.beginPath();g.moveTo(px,20);g.lineTo(px,30+H);g.stroke();
    g.fillStyle=color;g.font='13px sans-serif';g.textAlign='center';
    g.fillText(label,Math.min(px,c.width-60),16);
  }
  vline(median,'#0e7c86','中位數 '+L.fmt(median,1)+' 萬');
  vline(mean,'#b03a5b','平均 '+L.fmt(mean,1)+' 萬');
  g.fillStyle='#5a6b7c';g.textAlign='center';
  g.fillText('月薪（萬元）→',c.width/2,30+H+26);
  L.el('metrics').innerHTML=
    L.metric('平均月薪',L.fmt(mean,1)+' 萬','被老闆一人拉高')+
    L.metric('中位數月薪',L.fmt(median,1)+' 萬','一半人高於、一半低於')+
    L.metric('低於平均的人',L.pct(belowMean,0),'「多數人低於平均」不奇怪')+
    L.metric('老闆月薪',L.fmt(medianEmp*mult,0)+' 萬','員工中位數的 '+mult+' 倍');
}
L.init(updateLab);
""")

# ============ E 倫理、隱私與安全 ============
lab(cat="E", slug="quasi-identifier", title="拼圖式個資外洩",
 blurb="郵遞區號＋生日＋性別，一步步縮小到個人。",
 goal="量化準識別碼的組合如何把匿名資料縮小到只剩一個人。",
 myth="「沒寫名字就匿名」——幾個看似無害的欄位拼起來，就能指認個人。",
 teacher="釋出資料做研究前，哪些欄位該模糊化？模糊到什麼程度才安全？",
 time="12 分鐘", closing="匿名不是刪掉名字，是讓每一組欄位都對應到夠多人。",
 controls="「資料庫人數」滑桿（1,000–1,000,000 人）、四個欄位勾選（郵遞區號／出生年月日／性別／就讀學校）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>資料庫人數 <b id="popVal"></b></span>
<input type="range" id="pop" data-unit=" (log10)" min="3" max="6" step="0.1" value="5"></label>
</div>
<label class="check"><input type="checkbox" id="qZip"> 郵遞區號（約 370 個區）</label>
<label class="check"><input type="checkbox" id="qBirth"> 出生年月日（約 36,500 種）</label>
<label class="check"><input type="checkbox" id="qGender"> 性別（2 種）</label>
<label class="check"><input type="checkbox" id="qSchool"> 就讀學校（約 3,000 所）</label>
<canvas class="viz" id="viz" width="680" height="240" style="margin-top:1rem"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">匿名集合大小＝資料庫人數 ÷ 欄位組合數。集合剩 1 人上下，就等於指名道姓。滑桿是人數的 log10（3＝一千人、6＝一百萬人）。</p>
""",
 js=r"""
function updateLab(){
  var pop=Math.round(Math.pow(10,L.v('pop')));
  var combos=1,used=[];
  if(L.chk('qZip')){combos*=370;used.push('郵遞區號');}
  if(L.chk('qBirth')){combos*=36500;used.push('生日');}
  if(L.chk('qGender')){combos*=2;used.push('性別');}
  if(L.chk('qSchool')){combos*=3000;used.push('學校');}
  var anonSet=pop/combos;
  var uniqueProb=1-Math.exp(-1/Math.max(anonSet,0.001));
  if(anonSet>=50)uniqueProb=0.001;
  else if(anonSet>=5)uniqueProb=1/anonSet*0.6;
  L.bars('viz',[
    {label:'資料庫人數（log）',value:Math.log10(pop),max:6,color:'#8aa5b8',text:pop.toLocaleString()+' 人'},
    {label:'欄位組合數（log）',value:Math.log10(combos),max:11,color:'#c2622d',text:combos.toLocaleString()+' 種'},
    {label:'匿名集合大小',value:Math.min(100,anonSet),max:100,color:anonSet<5?'#b03a5b':'#0e7c86',
      text:anonSet>=100?'100+ 人':L.fmt(anonSet,1)+' 人'}
  ]);
  L.el('metrics').innerHTML=
    L.metric('匿名集合',anonSet>=1000?Math.round(anonSet).toLocaleString()+' 人':L.fmt(anonSet,2)+' 人','同欄位組合的人數')+
    L.metric('被指認風險',anonSet<1?'幾乎確定是唯一一人':(anonSet<5?'高度危險':(anonSet<50?'需注意':'相對安全')),'集合越小越危險')+
    L.metric('已拼上的欄位',used.length?used.join('＋'):'（無）','每個欄位都在縮小範圍')+
    L.metric('防護做法','模糊化欄位','生日改年份、郵遞區號改縣市');
}
L.init(updateLab);
""")

lab(cat="E", slug="fairness-metrics", title="公平指標互相打架",
 blurb="調門檻看兩族群錯誤率，找不到全贏解。",
 goal="理解不同公平定義（等錯誤率、等預測值）無法同時滿足的取捨。",
 myth="「公平只有一種定義」——指標之間會互相打架，選哪個是價值決定。",
 teacher="你選的門檻讓哪個指標公平、哪個不公平？這個取捨該由誰決定？",
 time="15 分鐘", closing="先講清楚你要哪一種公平，再談門檻——數學不會替你選價值。",
 controls="「核准門檻」滑桿（0.1–0.9）、「兩族群基礎率差距」滑桿（0–30 個百分點）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>核准門檻 <b id="thrVal"></b></span>
<input type="range" id="thr" min="0.1" max="0.9" step="0.01" value="0.5"></label>
<label class="ctrl"><span>兩族群基礎率差距 <b id="gapVal"></b></span>
<input type="range" id="gap" min="0" max="30" step="1" value="15" data-unit=" 個百分點"></label>
</div>
<canvas class="viz" id="viz" width="680" height="340"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">情境：貸款核准模型對甲、乙兩族群用同一門檻。兩族群實際還款率（基礎率）不同時，即使模型對兩邊一樣準，誤拒率與核准可信度也無法同時相等。</p>
""",
 js=r"""
function groupStats(thr,base){
  var tpr=1-L.cdf((thr-0.72)/0.16);
  var fpr=1-L.cdf((thr-0.32)/0.16);
  var ppv=(base*tpr)/(base*tpr+(1-base)*fpr);
  return {tpr:tpr,fpr:fpr,ppv:ppv,approve:base*tpr+(1-base)*fpr};
}
function updateLab(){
  var thr=L.v('thr'),gap=L.v('gap')/100;
  var a=groupStats(thr,0.5+gap/2),b=groupStats(thr,0.5-gap/2);
  L.bars('viz',[
    {label:'甲族群核准率',value:a.approve*100,max:100,color:'#0e7c86',text:L.pct(a.approve,0)},
    {label:'乙族群核准率',value:b.approve*100,max:100,color:'#c2622d',text:L.pct(b.approve,0)},
    {label:'甲：核准後真還款',value:a.ppv*100,max:100,color:'#0e7c86',text:L.pct(a.ppv,0)},
    {label:'乙：核准後真還款',value:b.ppv*100,max:100,color:'#c2622d',text:L.pct(b.ppv,0)},
    {label:'甲：會還卻被拒',value:(1-a.tpr)*100,max:100,color:'#8aa5b8',text:L.pct(1-a.tpr,0)},
    {label:'乙：會還卻被拒',value:(1-b.tpr)*100,max:100,color:'#5a6b7c',text:L.pct(1-b.tpr,0)}
  ]);
  L.el('metrics').innerHTML=
    L.metric('核准率差距',L.fmt(Math.abs(a.approve-b.approve)*100,1)+' 個百分點','結果平等指標')+
    L.metric('核准可信度差距',L.fmt(Math.abs(a.ppv-b.ppv)*100,1)+' 個百分點','預測值平等指標')+
    L.metric('誤拒率差距',L.fmt(Math.abs(a.tpr-b.tpr)*100,1)+' 個百分點','機會平等指標（同門檻時為 0）')+
    L.metric('結論','無法全贏','基礎率不同時三指標不能同時相等');
}
L.init(updateLab);
""")

lab(cat="E", slug="face-recognition-threshold", title="人臉辨識門檻",
 blurb="模擬數據調門檻，誤認與漏認的取捨。",
 goal="理解人臉辨識是相似度門檻判斷，誤認率與漏認率此消彼長。",
 myth="「辨識是是非題」——它輸出的是相似度分數，門檻決定一切。",
 teacher="門禁與抓逃犯，門檻各該偏哪邊？誤認的代價由誰承擔？",
 time="12 分鐘", closing="門檻設在哪，決定系統比較常冤枉人、還是比較常放過人。",
 controls="「相似度門檻」滑桿（0.3–0.95）、「每日比對次數」滑桿（100–100,000 次）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>相似度門檻 <b id="thrVal"></b></span>
<input type="range" id="thr" min="0.3" max="0.95" step="0.01" value="0.65"></label>
<label class="ctrl"><span>每日比對次數 <b id="triesVal"></b></span>
<input type="range" id="tries" data-unit=" (log10)" min="2" max="5" step="0.1" value="4"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">本人比對相似度平均 0.82、他人平均 0.45（常態分布）。滑桿是每日比對次數的 log10（2＝100 次、5＝十萬次）。比對量越大，同樣的誤認率變成越多真實冤案。</p>
""",
 js=r"""
function updateLab(){
  var thr=L.v('thr'),tries=Math.round(Math.pow(10,L.v('tries')));
  var far=1-L.cdf((thr-0.45)/0.11);
  var frr=L.cdf((thr-0.82)/0.09);
  var farCurve=[],frrCurve=[];
  for(var t=0.3;t<=0.95;t+=0.01){
    farCurve.push([t*100,(1-L.cdf((t-0.45)/0.11))*100]);
    frrCurve.push([t*100,L.cdf((t-0.82)/0.09)*100]);
  }
  L.lines('viz',[
    {pts:farCurve,color:'#b03a5b',label:'誤認率 FAR',lx:0,ly:0},
    {pts:frrCurve,color:'#1d6fb8',label:'漏認率 FRR',lx:110,ly:0}
  ],{xmax:100,ymax:60,markerX:thr*100,xlabel:'相似度門檻（×100）',ydec:0});
  L.el('metrics').innerHTML=
    L.metric('誤認率 FAR',L.pct(far,3),'他人被認成本人')+
    L.metric('漏認率 FRR',L.pct(frr,2),'本人被擋在門外')+
    L.metric('每日預期誤認',L.fmt(tries*far,1)+' 次','比對 '+tries.toLocaleString()+' 次/日')+
    L.metric('每日預期漏認',L.fmt(tries*frr,0)+' 次','需要人工複核的量');
}
L.init(updateLab);
""")

lab(cat="E", slug="copyright-citation", title="版權與引用",
 blurb="情境判斷：AI 生成、改寫、引用怎麼標示。",
 goal="依使用方式、取用比例、標示與否，判斷版權風險與正確標示做法。",
 myth="「AI 生的就沒版權問題」——輸入素材、輸出近似、標示義務都要分開看。",
 teacher="哪個情境風險最高？加了標示之後，風險降了還是只是比較誠實？",
 time="12 分鐘", closing="標示 AI 使用是誠實，取得授權才是合法——兩件事都要做。",
 controls="「使用情境」選單（4 種）、「取用原作比例」滑桿（0–100%）、「是否標示 AI 與來源」勾選",
 body=r"""
<div class="controls">
<label class="ctrl"><span>使用情境</span>
<select id="scene">
<option value="0">用 AI 生成插圖放進校刊</option>
<option value="1">請 AI 改寫新聞稿後刊登</option>
<option value="2">AI 摘要論文並引用結論</option>
<option value="3">AI 模仿某畫家風格做商品圖販售</option>
</select></label>
<label class="ctrl"><span>與原作相似／取用比例 <b id="amountVal"></b></span>
<input type="range" id="amount" data-unit=" (log10)" min="0" max="100" step="1" value="30" data-unit="%"></label>
<label class="check"><input type="checkbox" id="cite"> 有標示「AI 協助生成」與資料來源</label>
</div>
<canvas class="viz" id="viz" width="680" height="250"></canvas>
<div class="out" id="advice"></div>
<div class="metrics" id="metrics"></div>
<p class="note">風險分數是教學用簡化模型（情境基礎風險＋相似比例，標示可降誠信風險但不能消除侵權風險），不是法律意見；正式使用請查授權條款。</p>
""",
 js=r"""
var SCENES=[
 {base:25,advice:'校刊插圖：確認生成工具的使用條款允許出版使用，並標示 AI 生成；避免生成可辨識的真人或既有角色。'},
 {base:55,advice:'改寫新聞：事實不受版權保護，但表達方式受保護。改寫幅度小、結構照抄仍有風險；應查證事實、自己組織並註明出處。'},
 {base:35,advice:'摘要引用：摘要是合理使用常見型態，但結論與數字必須回原文核對，並完整引用作者、年份、出處。'},
 {base:75,advice:'風格模仿販售：風格本身通常不受保護，但若輸出近似特定作品、或用畫家姓名行銷，風險大幅上升；商業使用先取得法律意見。'}
];
function updateLab(){
  var sc=SCENES[parseInt(L.s('scene'),10)];
  var amount=L.v('amount'),cite=L.chk('cite');
  var legalRisk=Math.min(98,sc.base+amount*0.45);
  var integrityRisk=Math.max(3,(sc.base*0.7+amount*0.3)*(cite?0.35:1));
  L.bars('viz',[
    {label:'法律風險（簡化模型）',value:legalRisk,max:100,color:'#b03a5b',text:L.fmt(legalRisk,0)+' / 100'},
    {label:'誠信／標示風險',value:integrityRisk,max:100,color:'#c2622d',text:L.fmt(integrityRisk,0)+' / 100'}
  ]);
  L.el('advice').textContent=sc.advice+(cite?'':'\n目前未標示：加上 AI 使用與來源標示，可大幅降低誠信風險。');
  L.el('metrics').innerHTML=
    L.metric('法律風險',L.fmt(legalRisk,0)+' / 100',legalRisk>70?'高，先查授權':(legalRisk>45?'中，調整做法':'相對低'))+
    L.metric('誠信風險',L.fmt(integrityRisk,0)+' / 100',cite?'已標示':'未標示')+
    L.metric('相似比例',amount+'%','越高越接近重製')+
    L.metric('原則','標示≠授權','兩件事分開處理');
}
L.init(updateLab);
""")

lab(cat="E", slug="academic-integrity", title="學術誠信情境",
 blurb="作業情境分級：可用、需揭露、不可用。",
 goal="依 AI 參與程度、作業目的與揭露與否，判斷使用邊界。",
 myth="「用 AI＝作弊（或完全沒事）」——邊界取決於作業在評量什麼、你揭露了沒。",
 teacher="同樣的 AI 參與程度，為什麼在練習作業與考試裡結論不同？",
 time="12 分鐘", closing="先問這份作業在評量什麼能力，再決定 AI 可以幫到哪。",
 controls="「作業類型」選單（練習／報告／考試）、「AI 參與程度」滑桿（0–100%）、「是否主動揭露」勾選",
 body=r"""
<div class="controls">
<label class="ctrl"><span>作業類型</span>
<select id="kind">
<option value="practice">練習作業（練手感）</option>
<option value="report">專題報告（評量整合與表達）</option>
<option value="exam">考試（評量個人能力）</option>
</select></label>
<label class="ctrl"><span>AI 參與程度 <b id="involveVal"></b></span>
<input type="range" id="involve" min="0" max="100" step="1" value="40" data-unit="%"></label>
<label class="check"><input type="checkbox" id="disclose"> 主動揭露 AI 使用範圍</label>
</div>
<canvas class="viz" id="viz" width="680" height="250"></canvas>
<div class="out" id="verdict"></div>
<div class="metrics" id="metrics"></div>
<p class="note">參與程度參考：查資料/問概念約 10%、潤稿約 30%、產生大綱約 50%、整段代寫約 90%。分級依「評量目的被取代多少」計算。</p>
""",
 js=r"""
function updateLab(){
  var kind=L.s('kind'),inv=L.v('involve')/100,dis=L.chk('disclose');
  var strictness=kind==='exam'?1.6:(kind==='report'?1.0:0.55);
  var replaced=Math.min(1,inv*strictness);
  var level,advice;
  if(kind==='exam'&&inv>0.1){level='不可用';advice='考試評量的是個人當下能力，任何 AI 參與都取代了評量目的，揭露也不能使其合規。';}
  else if(replaced<0.25){level='可用';advice='AI 只扮演工具角色（查資料、潤稿），核心能力仍由你完成。';}
  else if(replaced<0.65){level=dis?'需揭露後可用':'需揭露';advice=dis?'已揭露使用範圍，老師能依此評量你的實際貢獻。':'參與程度已影響評量，必須主動揭露用了什麼、用在哪。';}
  else{level='不可用';advice='AI 已取代這份作業要評量的核心能力，即使揭露也不符合學習目的。';}
  var score=Math.round((1-replaced)*100);
  L.bars('viz',[
    {label:'AI 參與程度',value:inv*100,max:100,color:'#1d6fb8',text:L.pct(inv,0)},
    {label:'評量目的被取代',value:replaced*100,max:100,color:'#b03a5b',text:L.pct(replaced,0)},
    {label:'你的實際貢獻',value:score,max:100,color:'#3d7a3a',text:score+' / 100'}
  ]);
  L.el('verdict').textContent='分級：'+level+'。'+advice;
  L.el('metrics').innerHTML=
    L.metric('分級',level,'依評量目的判斷')+
    L.metric('實際貢獻',score+' / 100','老師真正能評量的部分')+
    L.metric('揭露狀態',dis?'已揭露':'未揭露','揭露降誠信風險、不改評量本質')+
    L.metric('判斷原則','評量什麼能力','先問目的，再定邊界');
}
L.init(updateLab);
""")

lab(cat="E", slug="phishing-red-flags", title="釣魚與 AI 詐騙",
 blurb="辨識訊息紅旗，選對查證動作。",
 goal="練習辨識釣魚訊息的紅旗訊號，並選擇不透過訊息本身的查證路徑。",
 myth="「文法好、 logo 對＝可信」——AI 生成讓詐騙訊息的表面品質不再是判準。",
 teacher="三封訊息裡哪封最危險？為什麼「打訊息裡的電話查證」是錯的？",
 time="12 分鐘", closing="不點連結、不回撥訊息裡的號碼——自己找官方管道查證。",
 controls="「訊息」選單（3 封）、五個紅旗勾選、「你的查證動作」選單（4 種）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>訊息</span>
<select id="msg">
<option value="0">簡訊：「您的包裹無法投遞，請於 24 小時內點連結補繳運費 35 元」</option>
<option value="1">Email：「銀行通知：帳戶異常，請立即登入驗證，逾時凍結」附精美 logo</option>
<option value="2">訊息：「媽媽我手機壞了，這是新號碼，急需 3 萬元匯到這個帳戶」</option>
</select></label>
<label class="ctrl"><span>你的查證動作</span>
<select id="action">
<option value="click">點訊息裡的連結看一看</option>
<option value="callback">打訊息裡附的電話查證</option>
<option value="official">自己查官方網站／App 查證</option>
<option value="ignore">不理會並封鎖、通報</option>
</select></label>
</div>
<label class="check"><input type="checkbox" id="rUrgent"> 紅旗：製造急迫感（限時、立即、逾時）</label>
<label class="check"><input type="checkbox" id="rLink"> 紅旗：要求點連結輸入資料或付款</label>
<label class="check"><input type="checkbox" id="rSender"> 紅旗：寄件者身分無法驗證（新號碼、怪網域）</label>
<label class="check"><input type="checkbox" id="rMoney"> 紅旗：要求匯款或提供驗證碼</label>
<label class="check"><input type="checkbox" id="rEmotion"> 紅旗：訴諸情緒（恐懼、親情、貪小便宜）</label>
<div class="out" id="verdict" style="margin-top:.8rem"></div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
var MSGS=[
 {flags:['rUrgent','rLink','rSender','rMoney'],note:'包裹詐騙：小額運費降低戒心，連結是假付款頁，輸入的卡號會被盜刷。'},
 {flags:['rUrgent','rLink','rSender','rEmotion'],note:'銀行釣魚：logo 與文法都能 AI 生成，網域才是破綻；銀行不會用 email 連結要你登入驗證。'},
 {flags:['rUrgent','rSender','rMoney','rEmotion'],note:'親友詐騙：新號碼＋急需匯款是經典組合；用舊號碼或當面確認，問只有家人知道的事。'}
];
var ACTIONS={
 click:[0,'危險：假網站會收割你輸入的一切。'],
 callback:[20,'危險：號碼是詐騙集團的，查證會被話術帶著走。'],
 official:[100,'正確：自己找官方管道，查證路徑不經對方之手。'],
 ignore:[85,'安全：不互動就沒損失；通報 165 或平台檢舉更好。']
};
function updateLab(){
  var msg=MSGS[parseInt(L.s('msg'),10)];
  var all=['rUrgent','rLink','rSender','rMoney','rEmotion'];
  var hit=0,falseAlarm=0;
  all.forEach(function(id){
    var isFlag=msg.flags.indexOf(id)>=0;
    if(L.chk(id)&&isFlag)hit++;
    if(L.chk(id)&&!isFlag)falseAlarm++;
  });
  var act=ACTIONS[L.s('action')];
  var score=Math.round(hit/msg.flags.length*60+act[0]*0.4-falseAlarm*5);
  score=Math.max(0,Math.min(100,score));
  L.el('verdict').textContent=msg.note+'\n你的查證動作：'+act[1];
  L.el('metrics').innerHTML=
    L.metric('紅旗辨識',hit+' / '+msg.flags.length,'誤勾 '+falseAlarm+' 個')+
    L.metric('查證動作得分',act[0]+' / 100','路徑對不對最重要')+
    L.metric('總分',score+' / 100',score>=80?'可以保護自己與家人':(score>=50?'再練一下查證路徑':'先停下來，別點任何東西'))+
    L.metric('鐵則','自己找官方管道','不點連結、不回撥附的號碼');
}
L.init(updateLab);
""")

# ============ F 用 AI 做事 ============
lab(cat="F", slug="task-decomposition", title="任務拆解",
 blurb="把大任務拆成步驟，看依賴關係決定總時間。",
 goal="理解大任務要拆成有依賴關係的步驟，總時間由關鍵路徑決定。",
 myth="「一句話就能完成大專案」——沒有拆解與依賴順序，AI 也只能亂做。",
 teacher="步驟拆得更細，總時間一定更短嗎？哪一步是關鍵路徑？",
 time="15 分鐘", closing="先拆步驟、排依賴，再交給 AI——順序對了，速度才有意義。",
 controls="「專案」選單（3 種）、「同時進行的步驟數」滑桿（1–4 條並行線）、「每步檢查時間」滑桿（0–30 分鐘）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>專案</span>
<select id="project">
<option value="0">做一份專題報告</option>
<option value="1">辦一場校園活動</option>
<option value="2">開發一個小網站</option>
</select></label>
<label class="ctrl"><span>同時進行的步驟數（並行線） <b id="parallelVal"></b></span>
<input type="range" id="parallel" min="1" max="4" step="1" value="2" data-unit=" 條"></label>
<label class="ctrl"><span>每步檢查時間 <b id="checkVal"></b></span>
<input type="range" id="check" min="0" max="30" step="5" value="10" data-unit=" 分鐘"></label>
</div>
<canvas class="viz" id="viz" width="680" height="340"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">每格是一個步驟，長度是工時（分鐘）。有依賴的步驟必須等前一步完成；沒有依賴的可以並行。總時間由最長的那條依賴鏈（關鍵路徑）決定。</p>
""",
 js=r"""
var PROJECTS=[
 [{n:'定題目',t:30,dep:-1},{n:'找資料',t:90,dep:0},{n:'做實驗',t:120,dep:0},
  {n:'整理數據',t:60,dep:2},{n:'寫內文',t:90,dep:1},{n:'做圖表',t:45,dep:3},
  {n:'排版校對',t:40,dep:4}],
 [{n:'定日期場地',t:40,dep:-1},{n:'邀講者',t:60,dep:0},{n:'宣傳報名',t:80,dep:0},
  {n:'準備器材',t:70,dep:1},{n:'排流程表',t:35,dep:1},{n:'彩排',t:50,dep:3},
  {n:'正式活動',t:120,dep:5}],
 [{n:'需求訪談',t:60,dep:-1},{n:'畫版面草圖',t:70,dep:0},{n:'寫前端',t:150,dep:1},
  {n:'寫後端',t:130,dep:0},{n:'串接測試',t:80,dep:2},{n:'修 bug',t:60,dep:4},
  {n:'上線部署',t:30,dep:5}]
];
function updateLab(){
  var steps=PROJECTS[parseInt(L.s('project'),10)];
  var parallel=L.v('parallel'),check=L.v('check');
  var start=[],end=[];
  steps.forEach(function(s,i){
    var depEnd=s.dep>=0?end[s.dep]:0;
    var laneReady=0;
    if(parallel<4){
      var running=steps.slice(0,i).map(function(_,j){return end[j];})
        .sort(function(a,b){return b-a;});
      laneReady=running.length>=parallel?running[parallel-1]:0;
    }
    start[i]=Math.max(depEnd,laneReady);
    end[i]=start[i]+s.t+check;
  });
  var total=Math.max.apply(null,end);
  var serial=steps.reduce(function(a,s){return a+s.t+check;},0);
  var c=L.el('viz'),g=c.getContext('2d');
  g.clearRect(0,0,c.width,c.height);
  var Lm=110,W=c.width-Lm-30,rowH=40;
  g.font='13px sans-serif';
  steps.forEach(function(s,i){
    var y=18+i*rowH;
    g.fillStyle='#33475c';g.textAlign='right';
    g.fillText(s.n,Lm-8,y+20);
    g.fillStyle='#e6eef3';g.fillRect(Lm,y,W,24);
    g.fillStyle=i===steps.length-1?'#b03a5b':'#3d7a3a';
    g.fillRect(Lm+W*start[i]/total,y,W*(s.t+check)/total,24);
    g.fillStyle='#14202e';g.textAlign='left';
    g.fillText((s.t+check)+' 分',Lm+W*end[i]/total+6,y+17);
  });
  L.el('metrics').innerHTML=
    L.metric('總時間',total+' 分鐘','約 '+L.fmt(total/60,1)+' 小時')+
    L.metric('全部串行要',serial+' 分鐘','並行省下 '+(serial-total)+' 分鐘')+
    L.metric('並行線',parallel+' 條','受依賴關係限制')+
    L.metric('檢查總成本',(check*steps.length)+' 分鐘','每步檢查換品質');
}
L.init(updateLab);
""")

lab(cat="F", slug="spec-acceptance", title="給 AI 的規格與驗收",
 blurb="補齊規格欄位，看產出合格率怎麼變。",
 goal="把驗收標準寫進規格，讓「好不好」變成可檢查的條件。",
 myth="「AI 應該自己猜到我要什麼」——沒寫的規格，它猜錯了你也沒立場退貨。",
 teacher="五個欄位裡，哪個是驗收時最先檢查的？沒寫會發生什麼事？",
 time="12 分鐘", closing="規格寫多清楚，驗收就多輕鬆——先定義合格，再開始生成。",
 controls="五個規格欄位勾選（輸入資料／輸出格式／限制條件／範例／驗收標準）、「任務複雜度」滑桿（1–5）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>任務複雜度 <b id="cxVal"></b></span>
<input type="range" id="cx" min="1" max="5" step="1" value="3"></label>
</div>
<label class="check"><input type="checkbox" id="sInput"> 輸入資料：給什麼資料、格式為何</label>
<label class="check"><input type="checkbox" id="sOutput"> 輸出格式：檔案型式、欄位、長度</label>
<label class="check"><input type="checkbox" id="sLimit"> 限制條件：不能用什麼、必須遵守什麼</label>
<label class="check"><input type="checkbox" id="sExample"> 範例：一個合格產出的樣子</label>
<label class="check"><input type="checkbox" id="sAccept"> 驗收標準：怎樣算通過、怎樣退回</label>
<canvas class="viz" id="viz" width="680" height="260" style="margin-top:1rem"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">合格率用 logistic 模型：規格完整度推高、複雜度拉低。「驗收標準」權重最高，因為它同時定義目標與檢查方法。</p>
""",
 js=r"""
var WEIGHTS={sInput:0.2,sOutput:0.2,sLimit:0.15,sExample:0.18,sAccept:0.27};
function updateLab(){
  var cx=L.v('cx'),score=0,missing=[];
  var names={sInput:'輸入資料',sOutput:'輸出格式',sLimit:'限制條件',sExample:'範例',sAccept:'驗收標準'};
  Object.keys(WEIGHTS).forEach(function(k){
    if(L.chk(k))score+=WEIGHTS[k];else missing.push(names[k]);
  });
  var pass=1/(1+Math.exp(-(score*6.5-cx*1.05-0.6)));
  var rounds=1/Math.max(pass,0.05);
  var hours=rounds*(0.5+cx*0.4);
  L.bars('viz',[
    {label:'規格完整度',value:score*100,max:100,color:'#3d7a3a',text:L.pct(score,0)},
    {label:'一次合格率',value:pass*100,max:100,color:'#0e7c86',text:L.pct(pass,0)},
    {label:'預期來回次數',value:Math.min(rounds,10),max:10,color:'#c2622d',text:L.fmt(rounds,1)+' 次'}
  ]);
  L.el('metrics').innerHTML=
    L.metric('一次合格率',L.pct(pass,0),'複雜度 '+cx+' 時')+
    L.metric('預期來回',L.fmt(rounds,1)+' 次','約 '+L.fmt(hours,1)+' 小時')+
    L.metric('缺的欄位',missing.length?missing.join('、'):'無，規格齊全','缺欄位＝用猜的')+
    L.metric('最關鍵欄位','驗收標準','定義合格才有得驗');
}
L.init(updateLab);
""")

lab(cat="F", slug="tool-selection", title="工具選擇",
 blurb="計算、搜尋、程式、推理，各配對的工具。",
 goal="依任務型態、資料量與正確性要求，為任務配對工具而非全丟給 LLM。",
 myth="「LLM 什麼都自己算」——算術、查證、大量資料都有專門工具更可靠。",
 teacher="哪種任務 LLM 裸答最危險？加上工具之後，人的工作變成什麼？",
 time="12 分鐘", closing="讓模型負責理解與規劃，讓工具負責計算與查證。",
 controls="「任務」選單（5 種）、「資料量」滑桿（10–100,000 筆，log）、「正確性要求」滑桿（50–100%）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>任務</span>
<select id="task">
<option value="0">算 37,482 × 96,315</option>
<option value="1">查今天某地天氣與班機</option>
<option value="2">統計一萬筆問卷的平均與分布</option>
<option value="3">寫一首畢業祝福詩</option>
<option value="4">規劃三天兩夜行程並核對營業時間</option>
</select></label>
<label class="ctrl"><span>資料量 <b id="sizeVal"></b></span>
<input type="range" id="size" data-unit=" (log10)" min="1" max="5" step="0.1" value="2"></label>
<label class="ctrl"><span>正確性要求 <b id="accVal"></b></span>
<input type="range" id="acc" min="50" max="100" step="1" value="90" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="300"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">資料量滑桿是 log10（1＝10 筆、5＝十萬筆）。四種做法依任務特性評分：純 LLM、LLM＋計算機、LLM＋搜尋、LLM＋寫程式執行。</p>
""",
 js=r"""
var TASKS=[
 {name:'大數乘法',base:[35,99,40,98],sizeEffect:[0,0,0,0]},
 {name:'即時資訊查詢',base:[25,20,95,55],sizeEffect:[0,0,0,0]},
 {name:'大量資料統計',base:[30,55,35,97],sizeEffect:[-14,-8,0,-1]},
 {name:'創意寫作',base:[92,30,45,35],sizeEffect:[0,0,0,0]},
 {name:'行程規劃＋核對',base:[58,45,90,70],sizeEffect:[-6,0,-2,-2]}
];
var TOOLS=['純 LLM 裸答','LLM＋計算機','LLM＋搜尋','LLM＋寫程式執行'];
var COLORS=['#8aa5b8','#1d6fb8','#0e7c86','#3d7a3a'];
function updateLab(){
  var task=TASKS[parseInt(L.s('task'),10)];
  var sizeLog=L.v('size'),need=L.v('acc');
  var scores=task.base.map(function(b,i){
    return Math.max(2,Math.min(99,b+task.sizeEffect[i]*(sizeLog-1)));
  });
  var items=TOOLS.map(function(name,i){
    return {label:name,value:scores[i],max:100,color:COLORS[i],
      text:L.fmt(scores[i],0)+' 分'+(scores[i]>=need?' ✓達標':'')};
  });
  L.bars('viz',items);
  var best=scores.indexOf(Math.max.apply(null,scores));
  L.el('metrics').innerHTML=
    L.metric('推薦做法',TOOLS[best],'預期正確率 '+L.fmt(scores[best],0)+'%')+
    L.metric('純 LLM 正確率',L.fmt(scores[0],0)+'%',scores[0]>=need?'此任務可裸答':'低於要求 '+need+'%')+
    L.metric('資料量',Math.round(Math.pow(10,sizeLog)).toLocaleString()+' 筆','量大時程式執行優勢放大')+
    L.metric('人的工作','選工具＋驗收','理解與規劃交給模型');
}
L.init(updateLab);
""")

lab(cat="F", slug="agent-loop", title="Agent 迴圈",
 blurb="plan→act→check，關掉 check 看錯誤怎麼累積。",
 goal="量化多步驟任務的錯誤累積，以及檢查步驟如何把成功率拉回來。",
 myth="「Agent 自主＝不用人看」——每步 95% 正確，20 步後只剩約三分之一。",
 teacher="步數變多時，check 的價值怎麼變？check 本身也會錯，怎麼辦？",
 time="15 分鐘", closing="自主程度要配上檢查密度——步數越長，越需要中途驗收。",
 controls="「任務步數」滑桿（1–40 步）、「每步出錯率」滑桿（1–30%）、「檢查抓錯率」滑桿（0–95%，0＝關掉 check）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>任務步數 <b id="stepsVal"></b></span>
<input type="range" id="steps" min="1" max="40" step="1" value="15" data-unit=" 步"></label>
<label class="ctrl"><span>每步出錯率 <b id="errVal"></b></span>
<input type="range" id="err" min="1" max="30" step="1" value="8" data-unit="%"></label>
<label class="ctrl"><span>檢查抓錯率（0＝關掉 check） <b id="catchVal"></b></span>
<input type="range" id="catch" min="0" max="95" step="1" value="80" data-unit="%"></label>
</div>
<canvas class="viz" id="viz" width="680" height="380"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">無檢查成功率＝(1−出錯率)<sup>步數</sup>。有檢查時，每步錯誤有機會被抓到並修正，有效出錯率降為出錯率×(1−抓錯率)。</p>
""",
 js=r"""
function updateLab(){
  var steps=L.v('steps'),err=L.v('err')/100,catchRate=L.v('catch')/100;
  var noCheck=[],withCheck=[];
  for(var n=1;n<=40;n++){
    noCheck.push([n,Math.pow(1-err,n)*100]);
    withCheck.push([n,Math.pow(1-err*(1-catchRate),n)*100]);
  }
  L.lines('viz',[
    {pts:noCheck,color:'#b03a5b',label:'無 check',lx:0,ly:0},
    {pts:withCheck,color:'#3d7a3a',label:'有 check',lx:80,ly:0}
  ],{xmax:40,ymax:100,markerX:steps,xlabel:'任務步數',ydec:0});
  var pNo=Math.pow(1-err,steps),pYes=Math.pow(1-err*(1-catchRate),steps);
  L.el('metrics').innerHTML=
    L.metric('無 check 成功率',L.pct(pNo),'('+L.fmt(1-err,2)+')^'+steps)+
    L.metric('有 check 成功率',L.pct(pYes),'抓錯率 '+L.fmt(catchRate*100,0)+'%')+
    L.metric('check 救回',L.fmt((pYes-pNo)*100,0)+' 個百分點','步數越長救越多')+
    L.metric('預期出錯步數',L.fmt(steps*err,1)+' 步','沒有檢查就一路錯下去');
}
L.init(updateLab);
""")

lab(cat="F", slug="human-approval-gates", title="人工核准點",
 blurb="依風險分級放核准閘門，算期望損失與延遲成本。",
 goal="依金額、不可逆性與自動化程度，決定哪裡該放人工核准閘門。",
 myth="「自動化程度越高越好」——不可逆的錯誤，一次就抵掉所有省下的時間。",
 teacher="哪種動作永遠該留人工核准？核准太頻繁又會出什麼問題？",
 time="12 分鐘", closing="自動化負責速度，核准點負責不闖大禍——兩者要一起設計。",
 controls="「單次金額／影響」滑桿（log，100–1,000,000 元）、「不可逆程度」滑桿（0–100%）、「每日執行次數」滑桿（1–1,000 次，log）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>單次金額／影響 <b id="amountVal"></b></span>
<input type="range" id="amount" data-unit=" (log10)" min="2" max="6" step="0.1" value="4"></label>
<label class="ctrl"><span>不可逆程度 <b id="irrevVal"></b></span>
<input type="range" id="irrev" min="0" max="100" step="1" value="60" data-unit="%"></label>
<label class="ctrl"><span>每日執行次數 <b id="freqVal"></b></span>
<input type="range" id="freq" data-unit=" (log10)" min="0" max="3" step="0.1" value="1"></label>
</div>
<canvas class="viz" id="viz" width="680" height="280"></canvas>
<div class="out" id="gate"></div>
<div class="metrics" id="metrics"></div>
<p class="note">假設 AI 每步出錯率 3%，人工核准能攔下 95% 錯誤、每次核准花 2 分鐘。金額與次數滑桿是 log10。期望損失＝次數×出錯率×金額×不可逆程度。</p>
""",
 js=r"""
function updateLab(){
  var amount=Math.round(Math.pow(10,L.v('amount')));
  var irrev=L.v('irrev')/100;
  var freq=Math.max(1,Math.round(Math.pow(10,L.v('freq'))));
  var errRate=0.03;
  var lossNoGate=freq*errRate*amount*irrev;
  var lossGate=freq*errRate*0.05*amount*irrev;
  var delayMin=freq*2;
  var riskScore=Math.min(100,(Math.log10(amount)-2)/4*45+irrev*40+Math.min(15,Math.log10(freq)*5));
  var level,advice;
  if(riskScore<30){level='全自動＋事後抽查';advice='金額小、可逆，自動化收益大於風險；保留紀錄供抽查即可。';}
  else if(riskScore<60){level='自動執行＋異常時核准';advice='一般情況自動跑，金額或對象異常時才跳人工確認。';}
  else{level='每筆人工核准';advice='金額大或不可逆（付款、寄信、刪除），執行前必須有人看過具體內容。';}
  L.bars('viz',[
    {label:'無核准每日期望損失',value:Math.log10(lossNoGate+1),max:7,color:'#b03a5b',
      text:'NT$ '+Math.round(lossNoGate).toLocaleString()},
    {label:'有核准每日期望損失',value:Math.log10(lossGate+1),max:7,color:'#3d7a3a',
      text:'NT$ '+Math.round(lossGate).toLocaleString()},
    {label:'風險分數',value:riskScore,max:100,color:'#c2622d',text:L.fmt(riskScore,0)+' / 100'}
  ]);
  L.el('gate').textContent='建議閘門：'+level+'。'+advice;
  L.el('metrics').innerHTML=
    L.metric('建議閘門',level,'風險分數 '+L.fmt(riskScore,0))+
    L.metric('無核准期望損失','NT$ '+Math.round(lossNoGate).toLocaleString()+'/日','出錯率 3% 假設')+
    L.metric('有核准期望損失','NT$ '+Math.round(lossGate).toLocaleString()+'/日','攔下 95% 錯誤')+
    L.metric('核准時間成本',delayMin+' 分鐘/日',freq+' 次 × 2 分鐘');
}
L.init(updateLab);
""")

lab(cat="F", slug="cost-speed-quality", title="成本×速度×品質",
 blurb="選模型規格跑任務，看三者取捨與總帳。",
 goal="用總成本（模型費＋返工＋等待）比較模型規格，而非只看單價或最強。",
 myth="「最強模型永遠最好」——任務簡單時，貴模型只是把錢燒在不需要的地方。",
 teacher="哪種任務值得用最強模型？返工成本算進去後，答案變了嗎？",
 time="12 分鐘", closing="選模型看總帳：單價、返工、等待一起算，才知道誰便宜。",
 controls="「任務難度」滑桿（1–5）、「每月任務量」滑桿（100–100,000 次，log）、「人工返工成本」滑桿（NT$10–2,000／次，log）",
 body=r"""
<div class="controls">
<label class="ctrl"><span>任務難度 <b id="diffVal"></b></span>
<input type="range" id="diff" min="1" max="5" step="1" value="3"></label>
<label class="ctrl"><span>每月任務量 <b id="volumeVal"></b></span>
<input type="range" id="volume" data-unit=" (log10)" min="2" max="5" step="0.1" value="3.3"></label>
<label class="ctrl"><span>人工返工成本 <b id="reworkVal"></b></span>
<input type="range" id="rework" data-unit=" (log10)" min="1" max="3.3" step="0.1" value="2.3"></label>
</div>
<canvas class="viz" id="viz" width="680" height="320"></canvas>
<div class="metrics" id="metrics"></div>
<p class="note">三種規格：小模型（快、便宜、品質低）、中模型、大模型（慢、貴、品質高）。總成本＝模型費用＋不合格率×返工成本。任務量與返工成本滑桿是 log10。</p>
""",
 js=r"""
var MODELS=[
 {name:'小模型',price:0.06,latency:0.6,skill:2.2,color:'#8aa5b8'},
 {name:'中模型',price:0.45,latency:2.2,skill:3.6,color:'#1d6fb8'},
 {name:'大模型',price:2.8,latency:6.5,skill:4.7,color:'#3d7a3a'}
];
function updateLab(){
  var diff=L.v('diff');
  var volume=Math.round(Math.pow(10,L.v('volume')));
  var reworkCost=Math.round(Math.pow(10,L.v('rework')));
  var results=MODELS.map(function(m){
    var pass=1/(1+Math.exp(-(m.skill-diff)*1.5));
    var total=volume*(m.price+(1-pass)*reworkCost);
    return {name:m.name,pass:pass,total:total,latency:m.latency,color:m.color,
      modelFee:volume*m.price,reworkFee:volume*(1-pass)*reworkCost};
  });
  var maxTotal=Math.max.apply(null,results.map(function(r){return r.total;}));
  L.bars('viz',results.map(function(r){
    return {label:r.name+' 總成本/月',value:Math.log10(r.total+1),
      max:Math.log10(maxTotal+1),color:r.color,
      text:'NT$ '+Math.round(r.total).toLocaleString()+'（合格率 '+L.pct(r.pass,0)+'）'};
  }));
  var best=results.slice().sort(function(a,b){return a.total-b.total;})[0];
  L.el('metrics').innerHTML=
    L.metric('總成本最低',best.name,'NT$ '+Math.round(best.total).toLocaleString()+' / 月')+
    L.metric('每月任務量',volume.toLocaleString()+' 次','難度 '+diff+' / 5')+
    L.metric('返工成本','NT$ '+reworkCost.toLocaleString()+' / 次','不合格就付這筆')+
    L.metric('判準','總帳，不是單價','模型費＋返工＋等待一起看');
}
L.init(updateLab);
""")

# ============ 模板與產出 ============
SISTER_LINKS = """
<div class="topbar"><nav>
<span class="brand">CAVEDU Playground</span>
<a href="__HOME__">AI Literacy（本站）</a>
<a href="https://cavedunissin.github.io/cavedu-steam-playground/">STEAM</a>
<a href="https://cavedunissin.github.io/cavedu-physical-ai-playground/">Physical AI</a>
<a href="https://cavedunissin.github.io/cavedu-maker-playground/">Maker（姊妹站）</a>
</nav></div>
"""

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CAVEDU AI Literacy Playground｜看懂 AI、查證 AI、安全地用 AI</title>
<meta name="description" content="36 個互動 lab：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用。不需帳號、不需 API Key，瀏覽器打開就能玩。">
<link rel="stylesheet" href="assets/lab.css">
</head>
<body>
__TOPBAR__
<main class="wrap">
<section class="hero">
<h1>AI Literacy Playground</h1>
<p>看懂 AI、查證 AI、安全地用 AI。對象：國中以上學生、教師、一般成人。每個 lab 都能動手調參數、即時看到數字變化，並打破一個常見誤解。</p>
<p class="count">本站共有 <b id="totalCount">…</b> 個 lab，全部可玩，不需帳號、不需 API Key。</p>
</section>
<div class="toolbar">
<div class="filters" id="filters"></div>
<div class="search"><input type="search" id="search" placeholder="搜尋 lab（標題或關鍵字）" aria-label="搜尋 lab"></div>
</div>
<p class="showing" id="showing"></p>
<div class="grid" id="grid"></div>
<footer class="site">
<p>CAVEDU Education｜四站互連：<a href="https://cavedunissin.github.io/cavedu-steam-playground/">STEAM Playground</a>、<a href="https://cavedunissin.github.io/cavedu-physical-ai-playground/">Physical AI Playground</a>、<a href="https://cavedunissin.github.io/cavedu-maker-playground/">Maker Playground（姊妹站）</a>。本站 lab 數由清單資料自動計算，清單裡每一格都可玩。</p>
</footer>
</main>
<script>
"use strict";
var CATS = __CATS_JSON__;
var LABS = __LABS_JSON__;
var activeCat = "ALL";
function catOf(code){ for (var i=0;i<CATS.length;i++) if (CATS[i][0]===code) return CATS[i]; return CATS[0]; }
function renderFilters(){
  var html = '<button type="button" data-cat="ALL" class="' + (activeCat==="ALL"?"on":"") + '">全部</button>';
  CATS.forEach(function(c){
    var n = LABS.filter(function(l){return l.cat===c[0];}).length;
    html += '<button type="button" data-cat="' + c[0] + '" class="' + (activeCat===c[0]?"on":"") + '">' + c[0] + '. ' + c[1] + '（' + n + '）</button>';
  });
  document.getElementById("filters").innerHTML = html;
  document.querySelectorAll("#filters button").forEach(function(btn){
    btn.addEventListener("click", function(){ activeCat = btn.dataset.cat; renderFilters(); render(); });
  });
}
function filteredLabs(){
  var q = document.getElementById("search").value.trim().toLowerCase();
  return LABS.filter(function(l){
    if (activeCat !== "ALL" && l.cat !== activeCat) return false;
    if (!q) return true;
    var hay = (l.title + " " + l.blurb + " " + l.slug + " " + catOf(l.cat)[1]).toLowerCase();
    return hay.indexOf(q) >= 0;
  });
}
function render(){
  var list = filteredLabs();
  document.getElementById("showing").textContent =
    "顯示 " + list.length + " / " + LABS.length + " 個 lab" +
    (activeCat==="ALL" ? "" : "（分類：" + catOf(activeCat)[1] + "）");
  document.getElementById("grid").innerHTML = list.map(function(l){
    var c = catOf(l.cat);
    return '<a class="card" style="--c:' + c[3] + '" href="labs/' + l.slug + '.html">' +
      '<span class="tag">' + c[0] + '．' + c[1] + '</span>' +
      '<h3>' + l.title + '</h3><p>' + l.blurb + '</p>' +
      '<p class="meta">建議時間 ' + l.time + '</p></a>';
  }).join("") || '<p class="note">沒有符合的 lab，換個關鍵字或分類試試。</p>';
}
document.getElementById("totalCount").textContent = LABS.length;
document.getElementById("search").addEventListener("input", render);
renderFilters();
render();
</script>
</body>
</html>
"""

LAB_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__｜CAVEDU AI Literacy Playground</title>
<meta name="description" content="__BLURB__">
<link rel="stylesheet" href="../assets/lab.css">
</head>
<body>
__TOPBAR__
<main class="wrap">
<p class="crumb"><a href="../index.html">← 回 AI Literacy Playground 首頁</a></p>
<p class="catline"><span style="color:__CATCOLOR__;font-weight:700">__CATCODE__．__CATNAME__</span>（__CATSUB__）</p>
<h1 class="lab">__TITLE__</h1>
<div class="meta-grid">
<div class="meta-box"><h4>學習目標</h4><p>__GOAL__</p></div>
<div class="meta-box"><h4>要打破的誤解</h4><p>__MYTH__</p></div>
<div class="meta-box"><h4>教師提問</h4><p>__TEACHER__</p></div>
<div class="meta-box"><h4>建議時間</h4><p>__TIME__</p></div>
</div>
<section class="panel">
<h2>動手玩</h2>
__BODY__
</section>
<section class="promptbox">
<h2>複製這段 prompt 問 AI</h2>
<pre id="promptText">__PROMPT__</pre>
<button class="btn" id="copyPrompt" type="button">複製 prompt</button>
</section>
<p class="closing">__CLOSING__</p>
<p class="crumb"><a href="../index.html">← 回首頁看全部 lab</a></p>
<footer class="site"><p>CAVEDU Education｜AI Literacy Playground：看懂 AI、查證 AI、安全地用 AI。</p></footer>
</main>
<script src="../assets/lab.js"></script>
<script>
__JS__
</script>
</body>
</html>
"""

def prompt_for(l):
    return ("我在 CAVEDU AI Literacy Playground 玩「%s」這個 lab。頁面上有這些真實控制項：%s。"
            "學習目標是：%s 要打破的誤解是：%s "
            "請你先不要直接給結論，而是依序問我三個問題，帶我實際調整這些控制項、"
            "觀察畫面與數字（分數／誤差／機率／成本等量化回饋）怎麼變；"
            "最後請我用一句話總結這個 lab 的結論，你再幫我檢查說得對不對。"
            % (l["title"], l["controls"], l["goal"], l["myth"]))

def render_index():
    labs_json = json.dumps(
        [{"cat": l["cat"], "slug": l["slug"], "title": l["title"],
          "blurb": l["blurb"], "time": l["time"]} for l in LABS],
        ensure_ascii=False)
    cats_json = json.dumps(CATS, ensure_ascii=False)
    return (INDEX_TEMPLATE
            .replace("__TOPBAR__", SISTER_LINKS.replace("__HOME__", "index.html"))
            .replace("__CATS_JSON__", cats_json)
            .replace("__LABS_JSON__", labs_json))

def render_lab(l):
    cat = CAT[l["cat"]]
    page = LAB_TEMPLATE
    repl = {
        "__TOPBAR__": SISTER_LINKS.replace("__HOME__", "../index.html"),
        "__TITLE__": html.escape(l["title"]),
        "__BLURB__": html.escape(l["blurb"]),
        "__CATCOLOR__": cat[3], "__CATCODE__": cat[0],
        "__CATNAME__": cat[1], "__CATSUB__": cat[2],
        "__GOAL__": html.escape(l["goal"]), "__MYTH__": html.escape(l["myth"]),
        "__TEACHER__": html.escape(l["teacher"]), "__TIME__": html.escape(l["time"]),
        "__BODY__": l["body"], "__PROMPT__": html.escape(prompt_for(l)),
        "__CLOSING__": html.escape(l["closing"]), "__JS__": l["js"],
    }
    for k, val in repl.items():
        page = page.replace(k, val)
    return page

def render_readme():
    lines = [
        "# CAVEDU AI Literacy Playground",
        "",
        "看懂 AI、查證 AI、安全地用 AI。對象：國中以上學生、教師、一般成人。",
        "",
        "本站回答的問題：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用？",
        "不訓練真模型、不需帳號、不需 API Key、無外部 CDN，純 HTML/CSS/JS，離線可跑。",
        "",
        "四站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)、"
        "[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)、"
        "[Maker（姊妹站）](https://cavedunissin.github.io/cavedu-maker-playground/)。",
        "",
        "## 本機開啟",
        "",
        "```bash",
        "cd cavedu-ai-literacy-playground",
        "python3 -m http.server 8000",
        "# 瀏覽器開 http://localhost:8000",
        "```",
        "",
        "也可以直接用瀏覽器開 `index.html`（相對路徑連結皆可運作）。",
        "",
        "## 重新產生靜態檔",
        "",
        "```bash",
        "python3 generate.py   # 資料驅動，可重跑，產出一致",
        "```",
        "",
        "首頁 lab 數字由 lab 清單資料（JS array）自動計算，不手寫；清單裡每一格都可玩。",
        "",
        "## Lab 清單（%d 個）" % len(LABS),
        "",
    ]
    for code, name, sub, _color in CATS:
        group = [l for l in LABS if l["cat"] == code]
        lines.append("### %s. %s（%s，%d 個）" % (code, name, sub, len(group)))
        lines.append("")
        lines.append("| Lab | slug | 建議時間 |")
        lines.append("|---|---|---|")
        for l in group:
            lines.append("| %s | `labs/%s.html` | %s |" % (l["title"], l["slug"], l["time"]))
        lines.append("")
    lines += [
        "## 每個 lab 的共同規格",
        "",
        "- 至少 2 個真控制項（滑桿／選單／按鈕／輸入／勾選），調整即時改變畫面與量化回饋。",
        "- 學習目標一句、要打破的誤解、教師提問一句、建議時間。",
        "- 可複製 AI prompt（點名該頁真實控制項名稱與範圍）與複製按鈕。",
        "- 回首頁連結與結尾收束句。",
        "- 手機寬度可操作（responsive）。",
        "",
    ]
    return "\n".join(lines)

def main():
    assert len(LABS) == 36, "lab 數應為 36，實際 %d" % len(LABS)
    slugs = [l["slug"] for l in LABS]
    assert len(set(slugs)) == len(slugs), "slug 重複"
    for code, _n, _s, _c in CATS:
        n = sum(1 for l in LABS if l["cat"] == code)
        assert n == 6, "分類 %s 應為 6 個，實際 %d" % (code, n)
    os.makedirs(os.path.join(ROOT, "labs"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    def write(path, content):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("wrote", os.path.relpath(path, ROOT))
    write(os.path.join(ROOT, "assets", "lab.css"), CSS.strip() + "\n")
    write(os.path.join(ROOT, "assets", "lab.js"), LAB_JS.strip() + "\n")
    write(os.path.join(ROOT, "index.html"), render_index())
    for l in LABS:
        write(os.path.join(ROOT, "labs", l["slug"] + ".html"), render_lab(l))
    write(os.path.join(ROOT, "README.md"), render_readme())
    print("done: %d labs" % len(LABS))

if __name__ == "__main__":
    main()
