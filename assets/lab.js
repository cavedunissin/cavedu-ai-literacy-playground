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
  function softmax(logits,T){var t=Math.max(1e-4,T||0);var m=Math.max.apply(null,logits);
    var ex=logits.map(function(z){return Math.exp((z-m)/t);});
    var sum=ex.reduce(function(a,b){return a+b;},0);
    return ex.map(function(e){return e/sum;});}
  function metric(k,val,sub){return '<div class="metric"><div class="k">'+k+
    '</div><div class="v">'+val+'</div>'+(sub?'<div class="s">'+sub+'</div>':'')+'</div>';}
  function prepCanvas(c){
    if(!c)return null;
    if(!c.dataset.lw){c.dataset.lw=String(c.width);c.dataset.lh=String(c.height);}
    var lw=parseFloat(c.dataset.lw)||680,lh=parseFloat(c.dataset.lh)||320;
    var dpr=Math.min(window.devicePixelRatio||1,2);
    var tw=Math.round(lw*dpr),th=Math.round(lh*dpr);
    if(c.width!==tw||c.height!==th){c.width=tw;c.height=th;}
    c.style.aspectRatio=lw+" / "+lh;
    var g=c.getContext('2d');
    g.setTransform(dpr,0,0,dpr,0,0);
    return {g:g,W:lw,H:lh};
  }
  function ctx(id){var c=el(id);if(!c)return null;var p=prepCanvas(c);return p?p.g:null;}
  function clear(g,c){
    var lw=parseFloat(c.dataset.lw)||c.width,lh=parseFloat(c.dataset.lh)||c.height;
    g.clearRect(0,0,lw,lh);
  }
  function bars(id,items,unit){
    var c=el(id);if(!c)return;var p=prepCanvas(c);var g=p.g,W=p.W,H=p.H;
    g.clearRect(0,0,W,H);
    var Lm=150,Rm=76,Tm=14,rowH=(H-Tm-8)/Math.max(items.length,1);
    var max=0;items.forEach(function(it){max=Math.max(max,it.value);});
    if(it0max(items))max=it0max(items);
    if(max<=0)max=1;
    g.font='14px "Noto Sans TC",sans-serif';
    items.forEach(function(it,i){
      var y=Tm+i*rowH, bh=Math.min(30,rowH*0.62);
      g.fillStyle='#3b2d5c';g.textAlign='right';
      g.fillText(it.label,Lm-8,y+bh/2+5);
      g.fillStyle='#ede9fe';g.fillRect(Lm,y,W-Lm-Rm,bh);
      var fw=(W-Lm-Rm)*Math.max(0,Math.min(1,it.value/max));
      g.fillStyle=it.color||'#6d28d9';
      g.fillRect(Lm,y,fw,bh);
      g.fillStyle='#241533';g.textAlign='left';
      g.fillText(it.text!==undefined?it.text:fmt(it.value,1)+(unit||''),Lm+fw+6,y+bh/2+5);
    });
  }
  function it0max(items){return items.length&&items[0].max?items[0].max:0;}
  function lines(id,series,opt){
    var c=el(id);if(!c)return;var p=prepCanvas(c);var g=p.g,W=p.W,H=p.H;
    g.clearRect(0,0,W,H);
    opt=opt||{};var Lm=52,Rm=16,Tm=16,Bm=36;
    var xmax=opt.xmax,ymax=opt.ymax,ymin=opt.ymin||0;
    function X(x){return Lm+(W-Lm-Rm)*x/xmax;}
    function Y(y){return H-Bm-(H-Tm-Bm)*(y-ymin)/(ymax-ymin);}
    g.strokeStyle='#ddd6fe';g.lineWidth=1;g.font='12px "Noto Sans TC",sans-serif';g.fillStyle='#6b5b7a';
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
      sr.pts.forEach(function(pt,i){if(i===0)g.moveTo(X(pt[0]),Y(pt[1]));else g.lineTo(X(pt[0]),Y(pt[1]));});
      g.stroke();
      if(sr.label){g.fillStyle=sr.color;g.textAlign='left';
        g.fillText(sr.label,Lm+8+(sr.lx||0),Tm+14+(sr.ly||0));}
    });
  }
  function scatter(id,pts,opt){
    var c=el(id);if(!c)return;var p=prepCanvas(c);var g=p.g,W=p.W,H=p.H;
    g.clearRect(0,0,W,H);
    opt=opt||{};var Lm=40,Rm=14,Tm=14,Bm=34;
    function X(x){return Lm+(W-Lm-Rm)*x;}
    function Y(y){return H-Bm-(H-Tm-Bm)*y;}
    g.strokeStyle='#ddd6fe';g.lineWidth=1;g.strokeRect(Lm,Tm,W-Lm-Rm,H-Tm-Bm);
    g.font='12px "Noto Sans TC",sans-serif';g.fillStyle='#6b5b7a';g.textAlign='center';
    if(opt.xlabel)g.fillText(opt.xlabel,(Lm+W)/2,H-6);
    if(opt.ylabel){g.save();g.translate(13,(Tm+H-Bm)/2);g.rotate(-Math.PI/2);
      g.fillText(opt.ylabel,0,0);g.restore();}
    if(opt.boundary){g.strokeStyle='#be185d';g.lineWidth=2.5;g.beginPath();
      for(var i=0;i<=60;i++){var x=i/60,y=opt.boundary(x);
        y=Math.max(0,Math.min(1,y));
        if(i===0)g.moveTo(X(x),Y(y));else g.lineTo(X(x),Y(y));}
      g.stroke();}
    pts.forEach(function(pt){
      g.fillStyle=pt.c;g.globalAlpha=pt.a===undefined?0.85:pt.a;
      g.beginPath();g.arc(X(Math.max(0,Math.min(1,pt.x))),Y(Math.max(0,Math.min(1,pt.y))),
        pt.r||4.5,0,6.2832);g.fill();g.globalAlpha=1;});
  }
  function restoreStateFromUrl(){
    try{
      var raw=new URLSearchParams(location.search).get('s');
      if(!raw)return;
      var data=JSON.parse(decodeURIComponent(escape(atob(raw))));
      Object.keys(data).forEach(function(id){
        var e=el(id);if(!e)return;
        if(e.type==='checkbox')e.checked=!!data[id];
        else e.value=data[id];
      });
    }catch(err){}
  }
  function encodeStateUrl(){
    var state={};
    document.querySelectorAll('.panel input[id],.panel select[id]').forEach(function(e){
      if(e.type==='checkbox')state[e.id]=e.checked?1:0;
      else if(e.type!=='button'&&e.type!=='submit')state[e.id]=e.value;
    });
    var u=new URL(location.href);
    u.searchParams.set('s',btoa(unescape(encodeURIComponent(JSON.stringify(state)))));
    return u.toString();
  }
  function copyText(text,btn,okLabel){
    var old=btn?btn.textContent:'';
    function done(){if(btn){btn.textContent=okLabel||'已複製';setTimeout(function(){btn.textContent=old;},1600);}}
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(done,fallback);
    }else fallback();
    function fallback(){
      var ta=document.createElement('textarea');ta.value=text;
      document.body.appendChild(ta);ta.select();
      try{document.execCommand('copy');}catch(e){}
      document.body.removeChild(ta);done();
    }
  }
  function init(update){
    restoreStateFromUrl();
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
      var p=el('promptText');if(p)copyText(p.textContent,btn,'已複製');
    });
    run();
    return run;
  }
  return {el:el,v:v,s:s,chk:chk,fmt:fmt,pct:pct,rng:rng,gauss:gauss,cdf:cdf,
    softmax:softmax,metric:metric,prepCanvas:prepCanvas,bars:bars,lines:lines,
    scatter:scatter,init:init,ctx:ctx,encodeStateUrl:encodeStateUrl,copyText:copyText};
})();

/* Per-lab real view counter (GoatCounter public counts) */
document.addEventListener("DOMContentLoaded",function(){
  var nav=document.querySelector(".topbar nav"); if(!nav||document.getElementById("labVisits"))return;
  if(location.protocol==='file:')return;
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

/* ===== v7: Auto 2-Column Workbench + 4-Tab Knowledge Dock ===== */
document.addEventListener("DOMContentLoaded",function(){
  if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
  var slugMatch=location.pathname.match(/\/labs\/([^/]+)\.html$/);
  var slug=slugMatch?slugMatch[1]:"";
  var main=document.getElementById("main");
  if(!main)return;

  // 1. Auto 2-column workbench inside single-panel labs (skip Evidence Desk)
  var panel=main.querySelector("section.panel");
  if(panel && !panel.classList.contains("no-workbench") && !panel.querySelector(".wb-grid")){
    var children=Array.prototype.slice.call(panel.children);
    var h2=panel.querySelector(":scope > h2");
    var hasCanvasOrViz=panel.querySelector("canvas.viz, #ascii, #stream, #chips, #tbl, .metrics");
    if(hasCanvasOrViz){
      var grid=document.createElement("div");grid.className="wb-grid";
      var left=document.createElement("div");left.className="wb-left";
      var right=document.createElement("div");right.className="wb-right";
      children.forEach(function(ch){
        if(ch===h2)return;
        if(ch.matches(".controls,.btnrow,.type-btns,#out,#verdict,#verdict2,.out,.note,p.note,details.mini-note")){
          left.appendChild(ch);
        } else if(ch.matches("canvas,.metrics,#chips,#stream,#ascii,#tbl,table.tbl,.viz-wrap")){
          right.appendChild(ch);
        } else {
          left.appendChild(ch);
        }
      });
      // Only wrap if both columns actually have content
      if(left.children.length && right.children.length){
        grid.appendChild(left);grid.appendChild(right);
        panel.appendChild(grid);
        // Move any short .out box inside left column for instant control+verdict pairing
      }
    }
  }

  // 2. Build 4-Tab Knowledge Dock from existing DOM nodes + CAVEDU_CATALOG
  if(main.querySelector(".knowledge-dock"))return;
  var metaGrid=main.querySelector(":scope > .meta-grid");
  var folds=Array.prototype.slice.call(main.querySelectorAll(":scope > details.fold"));
  var teacherFold=folds.find(function(f){return !f.classList.contains("promptbox");});
  var promptFold=folds.find(function(f){return f.classList.contains("promptbox");});
  var closing=main.querySelector(":scope > .closing");
  var related=main.querySelector(":scope > section.related");
  if(!metaGrid && !teacherFold && !promptFold && !related)return;

  var cat=(window.CAVEDU_CATALOG && window.CAVEDU_CATALOG.labs && window.CAVEDU_CATALOG.labs[slug]) || null;
  var dock=document.createElement("section");
  dock.className="knowledge-dock";
  dock.setAttribute("aria-label","知識塢與學習資源");

  function esc(str){return String(str||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}
  function formatAPA(c){return c.authors+" ("+c.year+"). "+c.title+". "+c.venue+". "+c.url;}
  function formatBib(c){return "@article{"+c.key+",\n  author = {"+c.authors+"},\n  title = {"+c.title+"},\n  journal = {"+c.venue+"},\n  year = {"+c.year+"},\n  url = {"+c.url+"}\n}";}

  dock.innerHTML=
    '<div class="kd-tabs" role="tablist" aria-label="實驗室補充資料">'+
      '<button type="button" class="kd-tab" role="tab" id="kd-t1" aria-controls="kd-p1" aria-selected="true">🎯 核心觀念與迷思</button>'+
      '<button type="button" class="kd-tab" role="tab" id="kd-t2" aria-controls="kd-p2" aria-selected="false">📚 經典論文與時間軸</button>'+
      '<button type="button" class="kd-tab" role="tab" id="kd-t3" aria-controls="kd-p3" aria-selected="false">🧑‍🏫 教師提問與 AI 助教</button>'+
      '<button type="button" class="kd-tab" role="tab" id="kd-t4" aria-controls="kd-p4" aria-selected="false">🧭 延伸實驗與學習歷程</button>'+
    '</div>'+
    '<div class="kd-panel" role="tabpanel" id="kd-p1" aria-labelledby="kd-t1"></div>'+
    '<div class="kd-panel" role="tabpanel" id="kd-p2" aria-labelledby="kd-t2" hidden></div>'+
    '<div class="kd-panel" role="tabpanel" id="kd-p3" aria-labelledby="kd-t3" hidden></div>'+
    '<div class="kd-panel" role="tabpanel" id="kd-p4" aria-labelledby="kd-t4" hidden></div>';

  var p1=dock.querySelector("#kd-p1"),p2=dock.querySelector("#kd-p2"),p3=dock.querySelector("#kd-p3"),p4=dock.querySelector("#kd-p4");

  // Insert dock where metaGrid or first fold was
  var anchor=metaGrid||teacherFold||promptFold||closing||related;
  main.insertBefore(dock,anchor);

  // Tab 1: Core concept + myth + closing + curriculum badges
  if(cat){
    var gLabels=(window.CAVEDU_CATALOG.gradeLabels)||{};
    var gTxt=(cat.grades||[]).map(function(g){return gLabels[g]||g;}).join("／");
    p1.insertAdjacentHTML("beforeend",
      '<div class="kd-meta-row">'+
        '<span class="kd-badge moe">108 課綱：'+esc(cat.moe)+'</span>'+
        '<span class="kd-badge unesco">UNESCO 2024：'+esc(cat.unesco)+'</span>'+
        '<span class="kd-badge grade">適用年段：'+esc(gTxt)+'</span>'+
      '</div>');
  }
  if(metaGrid)p1.appendChild(metaGrid);
  if(closing)p1.appendChild(closing);

  // Tab 2: Academic Citations + Timeline Cards
  if(cat && cat.citations && cat.citations.length){
    var cHtml='<p class="note" style="margin:0 0 .5rem">本實驗室原理對應之經典同儕審查文獻與官方標準：</p>';
    cat.citations.forEach(function(c,i){
      cHtml+='<div class="cite-card">'+
        '<p class="cite-title">'+esc(c.title)+'</p>'+
        '<p class="cite-meta">'+esc(c.authors)+' ('+c.year+') · <em>'+esc(c.venue)+'</em></p>'+
        '<div class="cite-actions">'+
          '<a class="cite-btn" href="'+esc(c.url)+'" target="_blank" rel="noopener">開啟原文 ↗</a>'+
          '<button type="button" class="cite-btn" data-apa="'+i+'">📋 複製 APA</button>'+
          '<button type="button" class="cite-btn" data-bib="'+i+'">📋 複製 BibTeX</button>'+
        '</div></div>';
    });
    if(cat.papers && cat.papers.length){
      var pTitles=(window.CAVEDU_CATALOG.paperTitles)||{};
      cHtml+='<p class="note" style="margin:.9rem 0 .25rem;font-weight:700;color:var(--violet)">對應 AI 脈絡時間軸節點：</p><div class="tl-links">';
      cat.papers.forEach(function(ps){
        cHtml+='<a class="tl-card" href="../papers/'+esc(ps)+'.html">'+esc(pTitles[ps]||ps)+' →</a>';
      });
      cHtml+='</div>';
    }
    p2.innerHTML=cHtml;
    p2.querySelectorAll("[data-apa]").forEach(function(b){
      b.addEventListener("click",function(){window.L.copyText(formatAPA(cat.citations[+b.dataset.apa]),b,"已複製 APA");});
    });
    p2.querySelectorAll("[data-bib]").forEach(function(b){
      b.addEventListener("click",function(){window.L.copyText(formatBib(cat.citations[+b.dataset.bib]),b,"已複製 BibTeX");});
    });
  } else {
    p2.innerHTML='<p class="note">前往 <a href="../papers.html">AI 脈絡時間軸（51 個節點）→</a> 查看相關經典研究。</p>';
  }

  // Tab 3: Teacher Q + AI Prompt (collapsed preview by default!)
  if(teacherFold){
    var tText=teacherFold.querySelector("p");
    if(tText){
      p3.insertAdjacentHTML("beforeend",'<div class="meta-box" style="margin-bottom:.75rem"><h4>課堂蘇格拉底提問</h4><p>'+tText.innerHTML+'</p></div>');
    }
    teacherFold.remove();
  }
  if(promptFold){
    var pre=promptFold.querySelector("pre#promptText");
    var pStr=pre?pre.textContent:"";
    var box=document.createElement("div");
    box.innerHTML=
      '<div style="display:flex;flex-wrap:wrap;gap:.5rem;align-items:center">'+
        '<button type="button" class="btn" id="kdCopyPrompt">📋 一鍵複製 AI 引導 Prompt</button>'+
        '<button type="button" class="btn ghost" id="kdTogglePrompt" aria-expanded="false">👁 展開預覽原文</button>'+
      '</div>'+
      '<div class="prompt-preview" id="kdPromptWrap" hidden><pre>'+esc(pStr)+'</pre></div>';
    p3.appendChild(box);
    promptFold.remove();
    var cp=box.querySelector("#kdCopyPrompt"),tg=box.querySelector("#kdTogglePrompt"),wr=box.querySelector("#kdPromptWrap");
    cp.addEventListener("click",function(){window.L.copyText(pStr,cp,"已複製 Prompt");});
    tg.addEventListener("click",function(){
      var show=wr.hasAttribute("hidden");
      if(show){wr.removeAttribute("hidden");tg.setAttribute("aria-expanded","true");tg.textContent="🙈 收合預覽";}
      else{wr.setAttribute("hidden","");tg.setAttribute("aria-expanded","false");tg.textContent="👁 展開預覽原文";}
    });
  }

  // Tab 4: Related labs + Teacher link share + 108 課綱 Learning Portfolio Export
  if(related){
    var rLinks=Array.prototype.slice.call(related.querySelectorAll("a"));
    if(rLinks.length){
      var rHtml='<div class="related-grid">';
      rLinks.forEach(function(a){
        var b=a.querySelector("b"),sp=a.querySelector("span");
        rHtml+='<a class="related-card" href="'+esc(a.getAttribute("href"))+'"><b>'+esc(b?b.textContent:a.textContent)+'</b><span>'+esc(sp?sp.textContent:"")+'</span></a>';
      });
      rHtml+='</div>';
      p4.insertAdjacentHTML("beforeend",rHtml);
    }
    related.remove();
  }
  p4.insertAdjacentHTML("beforeend",
    '<div class="meta-box" style="margin-top:.4rem">'+
      '<h4>教師派課與 108 課綱學習歷程單（純本機，不蒐集個資）</h4>'+
      '<div class="portfolio-tools">'+
        '<label>實驗前預測<textarea id="pfPre" placeholder="調參數前，我預測結果會…"></textarea></label>'+
        '<label>實驗後發現<textarea id="pfPost" placeholder="觀察圖表與數據後，我發現…"></textarea></label>'+
      '</div>'+
      '<div style="display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.35rem">'+
        '<button type="button" class="btn" id="kdShareState">🔗 複製派課狀態連結</button>'+
        '<button type="button" class="btn ghost" id="kdExportPortfolio">📄 列印／存成 PDF 學習歷程</button>'+
      '</div>'+
    '</div>');

  var shareBtn=p4.querySelector("#kdShareState");
  if(shareBtn)shareBtn.addEventListener("click",function(){
    window.L.copyText(window.L.encodeStateUrl(),shareBtn,"已複製派課連結");
  });
  var expBtn=p4.querySelector("#kdExportPortfolio");
  if(expBtn)expBtn.addEventListener("click",function(){
    var sheet=document.getElementById("portfolioPrintSheet");
    if(!sheet){sheet=document.createElement("section");sheet.id="portfolioPrintSheet";main.appendChild(sheet);}
    var h1=main.querySelector("h1.lab");
    var title=h1?h1.textContent:document.title;
    var canvas=main.querySelector("canvas.viz");
    var imgHtml="";
    if(canvas){try{imgHtml='<h2>實驗圖表快照</h2><img src="'+canvas.toDataURL("image/png")+'" alt="實驗圖表快照">';}catch(e){}}
    var metricsEl=main.querySelector("#metrics");
    var mHtml="";
    if(metricsEl){
      var rows=Array.prototype.slice.call(metricsEl.querySelectorAll(".metric")).map(function(m){
        var k=m.querySelector(".k"),v=m.querySelector(".v"),s=m.querySelector(".s");
        return '<tr><th>'+esc(k?k.textContent:"")+'</th><td>'+esc(v?v.textContent:"")+'</td><td>'+esc(s?s.textContent:"")+'</td></tr>';
      }).join("");
      if(rows)mHtml='<h2>當下量化指標</h2><table>'+rows+'</table>';
    }
    var pre=p4.querySelector("#pfPre").value.trim()||"（未填寫）";
    var post=p4.querySelector("#pfPost").value.trim()||"（未填寫）";
    var citeHtml=(cat&&cat.citations&&cat.citations.length)?'<h2>學術參考文獻（APA）</h2><ul>'+cat.citations.map(function(c){return '<li>'+esc(formatAPA(c))+'</li>';}).join("")+'</ul>':"";
    sheet.innerHTML=
      '<h1>CAVEDU AI 素養學習歷程單</h1>'+
      '<p><strong>實驗名稱：</strong>'+esc(title)+'　｜　<strong>匯出時間：</strong>'+new Date().toLocaleString("zh-TW")+'</p>'+
      (cat?'<p><strong>課綱對齊：</strong>'+esc(cat.moe)+'　｜　<strong>UNESCO 2024：</strong>'+esc(cat.unesco)+'</p>':'')+
      imgHtml+mHtml+
      '<h2>學生反思紀錄</h2><table><tr><th>實驗前預測</th><td>'+esc(pre)+'</td></tr><tr><th>實驗後發現</th><td>'+esc(post)+'</td></tr></table>'+
      citeHtml+
      '<p style="font-size:.82rem;color:#666;margin-top:1.2rem">本表單於本機瀏覽器產生，未上傳任何個人資料。來源：CAVEDU AI Literacy Playground。</p>';
    document.body.classList.add("printing-portfolio");
    setTimeout(function(){window.print();setTimeout(function(){document.body.classList.remove("printing-portfolio");},400);},80);
  });

  // Tab switching logic
  var tabs=Array.prototype.slice.call(dock.querySelectorAll(".kd-tab"));
  var panels=Array.prototype.slice.call(dock.querySelectorAll(".kd-panel"));
  tabs.forEach(function(tab,idx){
    tab.addEventListener("click",function(){
      tabs.forEach(function(t,i){t.setAttribute("aria-selected",i===idx?"true":"false");});
      panels.forEach(function(p,i){if(i===idx)p.removeAttribute("hidden");else p.setAttribute("hidden","");});
    });
  });
});

/* Per-lab mischievous easter eggs (assets/fun-eggs-ai.js) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/fun-eggs-ai.js?v=3";
 document.head.appendChild(s);
})();

/* Big easter egg B: 阿吉金句抽卡 (assets/ajige-quote-card.js) */
(function(){
 if(!/\/labs\/[^/]+\.html$/.test(location.pathname))return;
 var s=document.createElement("script");
 s.src="../assets/ajige-quote-card.js?v=2";
 document.head.appendChild(s);
})();
