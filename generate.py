#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CAVEDU AI Literacy Playground 產生器（資料驅動，可重跑、產出一致）。
用法：python3 generate.py  → 產出 index.html、labs/*.html、papers.html、papers/*.html、assets/lab.css、assets/lab.js、README.md
純靜態、無 build、無外部 CDN。"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))

CATS = [
    ("A", "資料與學習", "AI 怎麼學", "#4338ca", "#eef2ff"),
    ("B", "生成式 AI 與語言模型", "模型怎麼生成", "#6d28d9", "#f3e8ff"),
    ("C", "影像、聲音與多模態", "AI 怎麼感知", "#0f766e", "#f0fdfa"),
    ("D", "判斷與查證", "數字素養", "#b45309", "#fffbeb"),
    ("E", "倫理、隱私與安全", "安全地用", "#be123c", "#fff1f2"),
    ("F", "AI 代理", "工作流與工具", "#1d4ed8", "#eff6ff"),
    ("G", "圖表與統計", "科學與統計基礎", "#0e7490", "#ecfeff"),
]
CAT = {c[0]: c for c in CATS}

# 統計腳本（須在四種頁面模板中保留，避免重跑產生器時被覆寫）
GOATCOUNTER_TAG = '<script data-goatcounter="https://cavedu.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'

# 由手動 HTML 維護、尚未遷入 generate.py LABS 的 7 個擴充實驗室與獨立頁
STANDALONE_LAB_SLUGS = [
    "sampling-bias",
    "error-bars",
    "chart-choice",
    "percent-change",
    "distribution-shape",
    "regression-to-mean",
    "model-scaling",
]
STANDALONE_PAGES = ["time-capsule.html"]
# 已升級為獨立互動架構（Evidence Desk），預設受保護不被舊模板覆寫
PROTECTED_LAB_SLUGS = ["hallucination-check"]

CSS = r"""
:root{--ink:#241533;--muted:#5b4b6b;--line:#e3d9ef;--bg:#faf6ef;--card:#fffdf8;
--violet:#4c1d95;--violet2:#6d28d9;--accent:#6d28d9;--paper:#faf6ef;--gold:#fbbf24;--gold-ink:#2e1065}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;
background:radial-gradient(1200px 500px at 85% -80px,#ede9fe 0,transparent 60%),var(--bg);color:var(--ink);line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--violet2)}
:focus-visible{outline:3px solid var(--violet2);outline-offset:2px;border-radius:6px}
.skip-link{position:absolute;left:-9999px;top:0;background:#2e1065;color:#fff;padding:10px 16px;font-weight:800;z-index:100;border-radius:0 0 8px 0}
.skip-link:focus{left:12px;top:0}
.topbar{position:sticky;top:0;z-index:40;background:rgba(46,16,101,.94);backdrop-filter:blur(10px);
color:#ede9fe;padding:.45rem 1rem;font-size:.9rem;border-bottom:1px solid rgba(255,255,255,.1)}
.topbar nav{max-width:1120px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;gap:.3rem .4rem}
.topbar .brand{color:#fff;font-weight:800;letter-spacing:.01em;margin-right:auto;padding:.35rem 0;white-space:nowrap}
.topbar a{color:#ddd6fe;text-decoration:none;padding:.38rem .75rem;border-radius:999px;font-weight:500;
transition:background .15s,color .15s;display:inline-flex;align-items:center;white-space:nowrap}
.topbar a:hover{background:rgba(255,255,255,.12);color:#fff;text-decoration:none}
.topbar a[aria-current="page"]{background:rgba(255,255,255,.18);color:#fff;font-weight:700;
box-shadow:inset 0 0 0 1px rgba(255,255,255,.22)}
.topbar a:focus-visible{outline-color:var(--gold)}
.wrap{max-width:1120px;margin:0 auto;padding:1.2rem 1rem 3rem}

/* Hero (asymmetric 2-column editorial layout) */
.hero{background:radial-gradient(680px 320px at 85% 0%,rgba(251,191,36,.24),transparent 60%),
radial-gradient(480px 260px at 10% 100%,rgba(167,139,250,.25),transparent 60%),
linear-gradient(135deg,#250d52,#4c1d95 55%,#6d28d9);
color:#f5f0ff;border-radius:22px;padding:1.9rem 2rem;margin:.2rem 0 1.4rem;
box-shadow:0 16px 38px rgba(46,16,101,.22);border:1px solid rgba(255,255,255,.12)}
.hero-grid{display:grid;grid-template-columns:1.38fr .92fr;gap:1.6rem;align-items:center}
.hero .kicker{display:inline-flex;align-items:center;gap:.45rem;letter-spacing:.22em;font-size:.76rem;
font-weight:700;color:#ddd6fe;margin:0 0 .45rem;text-transform:uppercase}
.hero .kicker::before{content:"";width:7px;height:7px;border-radius:999px;background:var(--gold)}
.hero h1{margin:0 0 .55rem;font-size:2.35rem;line-height:1.18;color:#fff;letter-spacing:-.01em;text-wrap:balance}
.hero h1 .en-badge{display:inline-block;font-size:.95rem;font-weight:700;letter-spacing:.04em;
color:var(--gold);background:rgba(255,255,255,.1);border:1px solid rgba(251,191,36,.35);
padding:.16rem .65rem;border-radius:999px;vertical-align:middle;margin-bottom:.45rem}
.hero .lead{margin:0 0 .9rem;color:#ede9fe;font-size:1.02rem;max-width:38em}
.audience-row{display:flex;flex-wrap:wrap;gap:.45rem;margin:0 0 1.15rem}
.audience-pill{display:inline-flex;align-items:center;gap:.35rem;background:rgba(255,255,255,.11);
border:1px solid rgba(255,255,255,.2);color:#f5f0ff;border-radius:999px;
padding:.22rem .72rem;font-size:.82rem;font-weight:600}
.cta-row{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center}
.cta{display:inline-flex;align-items:center;gap:.35rem;background:var(--gold);color:var(--gold-ink);
font-weight:800;text-decoration:none;border-radius:999px;padding:.62rem 1.35rem;
box-shadow:0 4px 14px rgba(251,191,36,.32);transition:transform .15s,background .15s}
.cta:hover{background:#fcd34d;transform:translateY(-1px)}
.cta.ghost{background:rgba(255,255,255,.08);color:#fff;border:1.5px solid rgba(221,214,254,.55);box-shadow:none}
.cta.ghost:hover{background:rgba(255,255,255,.16);border-color:#fff}
.cta:focus-visible{outline-color:#fff}
.hero .stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem;margin-top:1.35rem;
padding-top:1.1rem;border-top:1px solid rgba(255,255,255,.16)}
.hero .stat .num{font-size:2.1rem;font-weight:800;line-height:1;color:#fff;font-variant-numeric:tabular-nums}
.hero .stat .lbl{font-size:.82rem;color:#ddd6fe;margin-top:.25rem}

/* Integrated AI 脈絡 Spotlight inside Hero */
.papers-spotlight{display:flex;flex-direction:column;justify-content:space-between;text-decoration:none;
background:rgba(20,8,48,.52);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.18);
border-radius:16px;padding:1.25rem 1.35rem;color:#f5f0ff;
transition:transform .18s,background .18s,border-color .18s}
.papers-spotlight:hover{transform:translateY(-2px);background:rgba(20,8,48,.68);border-color:rgba(251,191,36,.6)}
.papers-spotlight:focus-visible{outline-color:var(--gold)}
.papers-spotlight .sp-top{display:flex;align-items:center;justify-content:space-between;gap:.6rem;margin-bottom:.55rem}
.papers-spotlight .sp-kicker{font-size:.76rem;font-weight:700;letter-spacing:.12em;color:var(--gold);text-transform:uppercase}
.papers-spotlight .sp-num{font-size:1.55rem;font-weight:800;line-height:1;color:var(--gold);
background:rgba(251,191,36,.14);border:1px solid rgba(251,191,36,.32);padding:.22rem .6rem;border-radius:10px;
font-variant-numeric:tabular-nums}
.papers-spotlight h2{margin:0 0 .45rem;font-size:1.18rem;line-height:1.35;color:#fff}
.papers-spotlight p{margin:0 0 .9rem;color:#ddd6fe;font-size:.88rem;line-height:1.55}
.papers-spotlight .go{font-weight:700;font-size:.9rem;color:var(--gold);display:inline-flex;align-items:center;gap:.3rem}

/* Legacy papers-entry kept for backwards compatibility */
.papers-entry{display:flex;flex-wrap:wrap;align-items:center;gap:1rem 1.6rem;text-decoration:none;
background:#2e1065;color:#f5f0ff;border-radius:16px;padding:1.4rem 1.6rem;margin:0 0 1.4rem;
box-shadow:0 10px 26px rgba(46,16,101,.22);transition:transform .15s}
.papers-entry:hover{background:#3b1478;transform:translateY(-2px)}
.papers-entry .big{font-size:2.6rem;font-weight:800;line-height:1;color:#fbbf24}
.papers-entry h2{margin:0;font-size:1.35rem;color:#fff}
.papers-entry p{margin:.2rem 0 0;color:#ddd6fe;font-size:.95rem}
.papers-entry .go{margin-left:auto;font-weight:700;color:#fbbf24;white-space:nowrap}

/* Toolbar: balanced controls + single-row / scrollable filters */
.toolbar-wrap{background:var(--card);border:1px solid var(--line);border-radius:16px;
padding:.95rem 1.05rem;margin:0 0 1rem;box-shadow:0 4px 16px rgba(76,29,149,.05)}
.toolbar-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.7rem;margin-bottom:.75rem}
.showing{color:var(--muted);font-size:.9rem;font-weight:600;margin:0}
.search{position:relative;flex:1 1 260px;max-width:340px}
.search input{width:100%;padding:.52rem 2.1rem .52rem .9rem;border:1px solid var(--line);border-radius:999px;
font:inherit;font-size:.92rem;background:#fff;color:var(--ink);transition:border-color .15s,box-shadow .15s}
.search input::-webkit-search-cancel-button{-webkit-appearance:none;appearance:none}
.search input:focus{outline:none;border-color:var(--violet2);box-shadow:0 0 0 3px rgba(109,40,217,.14)}
.search-clear{position:absolute;right:.45rem;top:50%;transform:translateY(-50%);border:0;background:transparent;
color:var(--muted);cursor:pointer;width:28px;height:28px;border-radius:999px;display:none;align-items:center;justify-content:center;font-size:1rem}
.search-clear.show{display:inline-flex}
.search-clear:hover{background:#ede9fe;color:var(--violet)}
.filters{display:flex;flex-wrap:wrap;gap:.38rem}
.filters button{display:inline-flex;align-items:center;gap:.32rem;border:1px solid var(--line);background:#fff;
border-radius:999px;padding:.34rem .68rem;cursor:pointer;font:inherit;font-size:.83rem;font-weight:600;
color:var(--ink);white-space:nowrap;transition:all .15s}
.filters button:hover{border-color:#c4b5fd;background:#faf5ff}
.filters button .dot{width:8px;height:8px;border-radius:999px;background:var(--fc,var(--violet));flex:none}
.filters button .cnt{font-size:.76rem;opacity:.75;font-variant-numeric:tabular-nums}
.filters button.on{background:var(--fc,var(--violet));color:#fff;border-color:var(--fc,var(--violet));
box-shadow:0 2px 8px rgba(46,16,101,.18)}
.filters button.on .dot{background:#fff}
.filters button.on .cnt{opacity:.92}

/* Lab Grid & Cards */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1rem}
.card{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--c,#6d28d9);
border-radius:14px;overflow:hidden;text-decoration:none;color:var(--ink);
display:flex;flex-direction:column;height:100%;transition:transform .16s,box-shadow .16s,border-color .16s}
.card:hover{transform:translateY(-3px);border-color:var(--c,#c4b5fd);box-shadow:0 10px 24px rgba(46,16,101,.11)}
.card-head{background:var(--c-soft,#f5f0ff);
background-image:radial-gradient(rgba(76,29,149,.07) 1px,transparent 1px);background-size:12px 12px;
color:var(--c,#4c1d95);padding:.7rem 1rem;
display:flex;align-items:center;gap:.6rem;border-bottom:1px solid rgba(0,0,0,.05)}
.card-head .icon-wrap{width:36px;height:36px;border-radius:10px;background:var(--c,#6d28d9);color:#fff;
display:flex;align-items:center;justify-content:center;flex:none;padding:5px;
box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 2px 6px rgba(0,0,0,.1)}
.card-head svg{width:100%;height:100%}
.card-head .card-idx{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.72rem;
font-weight:800;letter-spacing:.05em;color:var(--c,#4c1d95);opacity:.85}
.card-head .tag{margin-left:auto;font-size:.76rem;font-weight:700;letter-spacing:.02em;text-align:right;color:var(--c,#4c1d95)}
.card-body{display:flex;flex-direction:column;flex:1;padding:.95rem 1.05rem 1rem}
.card h3{margin:0 0 .38rem;font-size:1.06rem;line-height:1.35;color:var(--ink);font-weight:700}
.card:hover h3{color:var(--c,var(--violet))}
.card p{margin:0;font-size:.9rem;color:var(--muted);line-height:1.55}
.card .meta{margin-top:auto;padding-top:.85rem;display:flex;align-items:center;justify-content:space-between;gap:.5rem}
.timechip{display:inline-block;background:#ede9fe;color:var(--violet);border-radius:999px;
padding:.14rem .68rem;font-size:.78rem;font-weight:700}
.card .go-lab{font-size:.8rem;font-weight:700;color:var(--c,var(--violet2));opacity:.78;transition:transform .15s,opacity .15s}
.card:hover .go-lab{opacity:1;transform:translateX(2px)}

/* Empty Search State (spans full grid) */
.empty-state{grid-column:1 / -1;text-align:center;background:var(--card);border:1px dashed #c4b5fd;
border-radius:16px;padding:2.4rem 1.2rem;color:var(--muted)}
.empty-state p{margin:0 0 .9rem;font-size:1rem;color:var(--ink);font-weight:600}
.empty-state .btn{border-radius:999px;font-weight:700}

/* Footer */
footer.site{border-top:1px solid var(--line);margin-top:2.8rem;padding:1.4rem 0 .4rem;color:var(--muted);font-size:.88rem}
.footer-inner{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.8rem 1.5rem}
.footer-links{display:flex;flex-wrap:wrap;gap:.4rem 1rem}
.footer-links a{color:var(--violet2);text-decoration:none;font-weight:600}
.footer-links a:hover{text-decoration:underline}
.back-top{display:inline-flex;align-items:center;gap:.25rem;color:var(--violet);font-weight:700;text-decoration:none;
background:#ede9fe;padding:.32rem .8rem;border-radius:999px;font-size:.82rem}
.back-top:hover{background:#ddd6fe}
.crumb{font-size:.92rem;margin-bottom:.4rem}
h1.lab{color:var(--violet);font-size:1.9rem;margin:.2rem 0 .3rem;line-height:1.25}
.catline{color:var(--muted);font-size:.92rem;margin:0}
.blurb{color:var(--muted);margin:.2rem 0 .8rem;font-size:1.02rem}
.meta-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:.8rem;margin:1rem 0}
.meta-box{background:#fffdf8;border:1px solid var(--line);border-left:5px solid var(--violet2);
border-radius:10px;padding:.7rem 1rem}
.meta-box h4{margin:0 0 .25rem;font-size:.85rem;color:var(--violet2);letter-spacing:.06em}
.meta-box p{margin:0;font-size:.95rem}
.panel{background:#fffdf8;border:2px solid var(--violet2);border-radius:16px;padding:1.2rem;margin:1rem 0;
box-shadow:0 6px 22px rgba(76,29,149,.10)}
.panel h2{margin:.1rem 0 .8rem;font-size:1.25rem;color:var(--violet)}
.controls{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.8rem 1.4rem;margin-bottom:1rem}
.ctrl{display:block;font-size:.94rem}
.ctrl>span{display:flex;justify-content:space-between;gap:.6rem;margin-bottom:.25rem}
.ctrl b{color:var(--violet2);font-variant-numeric:tabular-nums}
.ctrl input[type=range]{width:100%;accent-color:var(--violet2)}
.ctrl select,.ctrl input[type=text],.ctrl textarea{width:100%;padding:.45rem .6rem;
border:1px solid var(--line);border-radius:8px;font:inherit;background:#fff}
.ctrl textarea{min-height:4.2em;resize:vertical}
.check{display:flex;gap:.5rem;align-items:flex-start;font-size:.94rem;padding:.25rem 0}
.check input{margin-top:.35rem;accent-color:var(--violet2);width:1.05rem;height:1.05rem}
.btn{background:var(--violet);color:#fff;border:0;border-radius:8px;padding:.5rem 1.1rem;
font:inherit;cursor:pointer}
.btn:hover{background:#5b21b6}
.btn.ghost{background:#fff;color:var(--violet);border:1px solid var(--line)}
.btnrow{display:flex;gap:.6rem;flex-wrap:wrap;margin:.4rem 0 1rem}
canvas.viz{width:100%;height:auto;background:#fdfaff;border:1px solid var(--line);border-radius:8px}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:.7rem;margin-top:1rem}
.metric{background:#ede9fe;border-radius:10px;padding:.7rem .9rem}
.metric .k{font-size:.82rem;color:var(--muted)}
.metric .v{font-size:1.55rem;font-weight:800;color:var(--violet);font-variant-numeric:tabular-nums;line-height:1.25}
.metric .s{font-size:.82rem;color:var(--muted)}
.note{font-size:.92rem;color:var(--muted)}
.out{background:#f5f0ff;border:1px solid var(--line);border-radius:8px;padding:.8rem 1rem;
margin-top:.8rem;white-space:pre-wrap;word-break:break-word;font-size:.95rem}
.chips{display:flex;flex-wrap:wrap;gap:.3rem;margin-top:.6rem}
.chip{background:#ede9fe;border:1px solid #ddd6fe;border-radius:5px;padding:.08rem .45rem;font-size:.88rem}
table.tbl{border-collapse:collapse;margin-top:.8rem;font-size:.93rem}
table.tbl th,table.tbl td{border:1px solid var(--line);padding:.35rem .7rem;text-align:right}
table.tbl th{background:#ede9fe;text-align:center}
details.fold{background:#fffdf8;border:1px solid var(--line);border-radius:12px;padding:.8rem 1.1rem;margin:1rem 0}
details.fold summary{cursor:pointer;font-weight:700;color:var(--violet);font-size:1.02rem}
details.fold p{margin:.6rem 0 0}
.promptbox{background:#2e1065;color:#ede9fe;border:0}
.promptbox summary{color:#fff}
.promptbox pre{white-space:pre-wrap;word-break:break-word;font:inherit;font-size:.94rem;margin:.7rem 0 .8rem}
.promptbox .btn{background:#7c3aed}
.closing{font-size:1.04rem;font-weight:700;color:var(--violet);background:#fff7e6;border:1px solid #fde68a;
border-left:5px solid #f59e0b;border-radius:12px;padding:.75rem 1.05rem;margin:1.3rem 0}
/* papers */
.era{margin:2rem 0}
.era-band{border-radius:16px;color:#fff;padding:1.3rem 1.5rem;
background:radial-gradient(600px 220px at 92% 0,rgba(255,255,255,.22),transparent 55%),linear-gradient(120deg,var(--ec),color-mix(in srgb,var(--ec) 72%,#2e1065));box-shadow:0 10px 26px rgba(46,16,101,.18)}
.era-band .years{font-size:2.4rem;font-weight:800;line-height:1.1}
.era-band h2{margin:.15rem 0 .3rem;font-size:1.4rem;color:#fff}
.era-band .q{font-size:1.08rem;font-weight:700;margin:.2rem 0}
.era-band p{margin:.2rem 0;color:#f3efff;max-width:46em}
.paper-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1rem;margin-top:1rem}
.paper-card{background:var(--card);border:1px solid var(--line);border-top:6px solid var(--ec);
border-radius:12px;padding:1rem;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;height:100%;transition:transform .15s,box-shadow .15s}
.paper-card:hover{transform:translateY(-3px);box-shadow:0 4px 16px rgba(76,29,149,.14)}
.paper-card .yr{font-size:1.9rem;font-weight:800;color:var(--ec);line-height:1}
.paper-card h3{margin:.35rem 0 .15rem;font-size:1.08rem;color:var(--violet)}
.paper-card .en{font-size:.8rem;color:var(--muted);margin:0 0 .4rem}
.paper-card p{margin:0;font-size:.92rem;color:var(--muted)}
.crit{display:inline-block;align-self:flex-start;background:#fef3c7;color:#92400e;border-radius:999px;
padding:.05rem .6rem;font-size:.8rem;font-weight:700;margin-top:auto}
.paper-hero{border-radius:20px;color:#fff;
background:radial-gradient(640px 280px at 92% -40px,rgba(251,191,36,.30),transparent 55%),linear-gradient(125deg,color-mix(in srgb,var(--ec) 78%,#1e0a45),var(--ec) 70%);
box-shadow:0 14px 34px rgba(46,16,101,.26);padding:2rem;margin:.4rem 0 1.2rem}
.paper-hero .yr{font-size:4rem;font-weight:800;line-height:1}
.paper-hero h1{margin:.4rem 0 .2rem;font-size:2rem;color:#fff;line-height:1.25}
.paper-hero .en{color:#f3efff;font-size:.95rem;margin:0}
.paper-hero .art{margin-top:1.2rem;background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.28);border-radius:16px;padding:.6rem 1rem;max-width:560px;backdrop-filter:blur(2px)}
.paper-hero svg{width:100%;max-width:520px;height:auto;margin:0 auto;display:block}
.block{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.1rem 1.3rem;margin:1rem 0;box-shadow:0 3px 14px rgba(76,29,149,.06)}
.block h2{margin:0 0 .45rem;font-size:1.15rem;color:var(--violet);display:flex;align-items:center;gap:.5rem}
.block h2::before{content:"";width:.55rem;height:1.05rem;border-radius:3px;background:linear-gradient(#f59e0b,#fbbf24)}
.block p{margin:.3rem 0}
.block .metaphor{background:#f5f0ff;border-radius:8px;padding:.6rem .9rem}
.lab-links{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:.6rem}
.lab-links a{background:#ede9fe;color:var(--violet);font-weight:700;text-decoration:none;
border-radius:999px;padding:.45rem 1rem}
.lab-links a:hover{background:#ddd6fe}
.top-q-title{color:var(--violet);font-size:1.4rem;margin:1.2rem 0 .2rem}
.top-grid{margin-bottom:1rem}
.paper-card.top-q{border-top-width:10px;background:linear-gradient(160deg,#fff7e6,#fffdf8)}
.paper-card.top-q h3{font-size:1.2rem}
.src{font-size:.85rem;color:var(--muted);margin-top:1.6rem;border-top:1px solid var(--line);padding-top:.8rem}
.stages{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1.2rem 1.3rem;margin:1rem 0;box-shadow:0 3px 14px rgba(76,29,149,.06)}
.stages h2{margin:0 0 .3rem;color:var(--violet);font-size:1.3rem}
.stages .sub{color:var(--muted);margin:.1rem 0 .6rem;font-size:.95rem}
.stage-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:.8rem;margin-top:.8rem}
.stage{border-radius:12px;padding:.9rem 1rem;color:#fff}
.stage .yr{font-size:.82rem;opacity:.85;font-weight:700;letter-spacing:.05em}
.stage h3{margin:.15rem 0 .3rem;font-size:1.12rem;color:#fff}
.stage p{margin:0;font-size:.9rem;color:#f3efff}
.shuffle-btn{background:#fff;border:1px solid var(--line);color:var(--violet);border-radius:999px;padding:.35rem 1rem;font:inherit;font-weight:700;cursor:pointer;margin-left:.6rem;vertical-align:middle}
.shuffle-btn:hover{background:#ede9fe}
.interactive{border:2px dashed #c4b5fd}
.interactive .hint{color:var(--muted);font-size:.9rem;margin:.2rem 0 .8rem}
.type-btns{display:flex;flex-wrap:wrap;gap:.45rem;margin-bottom:.8rem}
.type-btns button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:.4rem 1rem;font:inherit;font-weight:700;color:var(--violet);cursor:pointer}
.type-btns button.on{background:var(--violet);color:#fff}
@media(max-width:860px){.hero-grid{grid-template-columns:1fr;gap:1.1rem}}
@media(max-width:640px){
.topbar{padding:.38rem .75rem}
.topbar nav{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;gap:.35rem}
.topbar nav::-webkit-scrollbar{display:none}
.topbar .brand{font-size:.88rem;padding:.2rem .35rem .2rem 0;margin-right:.3rem}
.topbar a{padding:.35rem .68rem;font-size:.82rem}
.hero{padding:1.2rem 1rem;border-radius:18px;margin-bottom:1rem}
.hero .kicker{letter-spacing:.1em;font-size:.72rem}
.hero h1{font-size:1.65rem;line-height:1.22}
.hero .stat .num{font-size:1.65rem}
.hero .stat .lbl{font-size:.76rem}
h1.lab{font-size:1.5rem}
.paper-hero .yr{font-size:2.8rem}.era-band .years{font-size:1.8rem}
.toolbar-wrap{padding:.75rem .8rem}
.search{max-width:none;width:100%}
.filters{flex-wrap:nowrap;overflow-x:auto;padding-bottom:.25rem;-webkit-overflow-scrolling:touch;scrollbar-width:none}
.filters::-webkit-scrollbar{display:none}
.filters button{min-height:42px;padding:.4rem .8rem}
.wrap{padding:.85rem .8rem 2.4rem}}

/* ===== CAVEDU unified lab layout v1 (2026-12-29, benchmark: Physical vla.html one-screen) =====
   Structure/density unified across sites; AI-literacy violet #6d28d9 + paper bg kept.
   topbar 34px single row / title single line 18px+12px ellipsis, eyebrow hidden /
   injected egg row after lab / compact panel. Scoped to lab pages via :has(>h1.lab)
   so index/papers keep their editorial layout (topbar only). */
@media (min-width:641px){
.topbar{height:34px;padding:0 18px;overflow:hidden}
.topbar nav{max-width:1420px;height:34px;flex-wrap:nowrap;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;gap:2px}
.topbar nav::-webkit-scrollbar{display:none}
.topbar .brand{font-size:15px;padding:0;flex:none}
.topbar a{padding:3px 10px;font-size:13px;max-height:28px;flex:none}
.topbar #labVisits{padding:2px 10px!important;font-size:12px!important;max-height:28px;margin-left:8px!important;flex:none}
main.wrap:has(>h1.lab){display:flex;flex-wrap:wrap;align-items:baseline;column-gap:8px;max-width:1420px;padding:0 18px 8px}
main.wrap:has(>h1.lab)>*{flex:1 1 100%;min-width:0;order:10}
main.wrap:has(>h1.lab)>p.crumb:first-child,main.wrap:has(>h1.lab)>.catline{display:none}
main.wrap:has(>h1.lab)>h1.lab{order:1;flex:0 1 auto;max-height:30px;margin:6px 0 0;font-size:18px;line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
main.wrap:has(>h1.lab)>.blurb{order:1;flex:1 1 0;min-width:0;max-height:30px;margin:6px 0 0;font-size:12px;line-height:1.4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
main.wrap:has(>h1.lab)>.panel,main.wrap:has(>h1.lab)>.ed-desk{order:3;margin-top:6px}
main.wrap:has(>h1.lab)>.ai-fun-egg-row{order:20!important;margin:.8rem 0 0!important}
main.wrap:has(>h1.lab)>.meta-grid{order:21;margin:.8rem 0;gap:12px}
main.wrap:has(>h1.lab)>details.fold{order:22;margin:.6rem 0;padding:.55rem .9rem}
main.wrap:has(>h1.lab)>.closing{order:23;margin:.8rem 0}
main.wrap:has(>h1.lab)>.related{order:24}
main.wrap:has(>h1.lab)>p.crumb{order:25}
main.wrap:has(>h1.lab)>footer.site{order:26;margin-top:1.2rem}
.panel{padding:.8rem 1rem}
.panel h2{margin:0 0 .5rem;font-size:15px}
.controls{gap:.5rem 1.2rem;margin-bottom:.6rem}
.btnrow{margin:.2rem 0 .6rem;flex-wrap:nowrap;overflow-x:auto}
.btn{padding:.35rem .9rem}
canvas.viz{display:block;width:min(100%,880px);margin-inline:auto}
.metrics{gap:.5rem;margin-top:.6rem}
.metric{padding:.45rem .7rem}
.metric .v{font-size:1.3rem}
.panel .note{max-width:80ch}
.type-btns{flex-wrap:nowrap;overflow-x:auto;padding-bottom:.15rem;margin-bottom:.6rem}
.type-btns button{padding:4px 10px;font-size:11.5px;white-space:nowrap;flex:none}
}
@media print{main.wrap:has(>h1.lab){display:block}}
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
    {label:'甲族群準確率',value:accA*100,max:100,color:'#6d28d9',text:L.pct(accA)},
    {label:'乙族群準確率',value:accB*100,max:100,color:'#d97706',text:L.pct(accB)},
    {label:'整體準確率（各半）',value:overall*100,max:100,color:'#2e1065',text:L.pct(overall)},
    {label:'兩族群差距',value:Math.abs(accA-accB)*100,max:100,color:'#be185d',text:L.fmt(Math.abs(accA-accB)*100,1)+' 個百分點'}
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
<p class="note">紫色與橘色是兩類資料點（各 70 個，固定隨機種子）。紅線是你的分類邊界：線以上判紫色、以下判橘色。調三個滑桿，把準確率推到最高。</p>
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
    return {x:p.x,y:p.y,c:p.cls?'#6d28d9':'#d97706',r:wrong?7:4.5,a:wrong?1:0.75};
  });
  L.scatter('viz',draw,{boundary:boundary,xlabel:'特徵 1',ylabel:'特徵 2'});
  var acc=(tp+tn)/pts.length;
  L.el('metrics').innerHTML=
    L.metric('準確率',L.pct(acc),(tp+tn)+' / '+pts.length+' 個點分對')+
    L.metric('紫色被誤判',fn+' 個','假陰性')+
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
<p class="note">紫線＝訓練誤差（看過的題目），橘線＝測試誤差（沒看過的題目）。紅色虛線是你選的複雜度。噪聲越大，過擬合來得越早、越嚴重。</p>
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
    {pts:tr,color:'#6d28d9',label:'訓練誤差',lx:0,ly:0},
    {pts:te,color:'#d97706',label:'測試誤差',lx:90,ly:0}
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
<p class="note">紫點＝蘋果、橘點＝橘子，各 80 顆。分類器用「最近類別中心」判斷，只看你選的特徵。重疊程度越高，兩類在該特徵上越分不開。</p>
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
    return {x:p.color,y:p.shape,c:p.cls?'#6d28d9':'#d97706',r:pred===p.cls?4.5:7};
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
  L.lines('viz',[{pts:curve,color:'#6d28d9',label:'測試準確率 %'}],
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
    {label:'報告上的分數',value:reported*100,max:100,color:'#2e1065',text:L.pct(reported)},
    {label:'上線真實分數',value:skill*100,max:100,color:'#6d28d9',text:L.pct(skill)},
    {label:'灌水幅度',value:(reported-skill)*100,max:100,color:'#be185d',text:'+'+L.fmt((reported-skill)*100,1)+' 個百分點'}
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
    return {label:d.word,value:d.p*100,max:100,color:'#7c3aed',text:L.pct(d.p)};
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
      color:j===0?'#2e1065':'#7c3aed',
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
<p class="note">每格是一則訊息（第 1 則是你的重要指示）。紫色＝還在視窗內、灰色＝已被擠出。系統提示通常固定保留，這裡只算對話部分。</p>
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
    g.fillStyle=alive?(i===0?'#be185d':'#6d28d9'):'#d6cdea';
    g.fillRect(x+2,y,cellW-4,cellH);
    g.fillStyle='#fff';
    g.fillText(i===0?'指示':'#'+(i+1),x+cellW/2,y+21);
  }
  var rows=Math.ceil(msgs/cols);
  g.fillStyle='#3b2d5c';g.textAlign='left';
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
    {label:'規格完整度',value:score*100,max:100,color:'#7c3aed',text:L.pct(score,0)},
    {label:'一次合格機率',value:passProb*100,max:100,color:'#6d28d9',text:L.pct(passProb,0)},
    {label:'預期返工次數',value:rework,max:4,color:'#d97706',text:L.fmt(rework,1)+' 次'}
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
 blurb="先把 AI 回答拆成四句示範主張，標記該查證的疑點（本頁為止錯版，暫停自動判真偽）。",
 goal="練習把 AI 回答拆成一句句主張，找出需要查核的來源、數字與範圍，不在沒有原始資料時直接給真偽結論。",
 myth="「有引用格式＝引用是真的」——格式可以生成，必須真的查到原始來源與比較條件。",
 teacher="哪一句最像真的？如果手上沒有原始文件，你會先去哪個官方或一級來源核對？",
 time="15 分鐘", closing="沒有看到原始來源前，不猜真偽、不算假分數；先列出要查什麼。",
 controls="四句示範主張的疑點標記選單、「紀錄標記並顯示查證清單」按鈕、「重新開始」按鈕",
 body=r"""
<p class="note"><strong>止錯過渡版說明：</strong>以下四句為練習拆解疑點用的示範文字，本頁未附上可核對的原始文件，因此<strong>暫停自動判真偽與計分</strong>，也已移除原先未經實測的查證機率估算。請先標記每句最需要先查核的方向。</p>
<p class="note">示範段落：「根據 2023 年《自然》期刊的研究（Chen et al., 2023），台灣學生每日使用 AI 的比例達 87.4%。教育部已於 2024 年宣布全國中小學全面導入 AI 助教。研究顯示使用 AI 輔助的學生，數學成績平均提升 23%。另外，知名學者王大明教授指出，AI 將在五年內取代所有教師。」</p>
<div class="controls">
<label class="ctrl"><span>主張 1：引用期刊年份、作者與 87.4% 比例</span>
<select id="c1"><option value="">尚未標記</option><option value="source">需要查原始來源</option><option value="scope">需要確認範圍／條件</option><option value="insufficient">目前資料不足，暫無法判斷</option></select></label>
<label class="ctrl"><span>主張 2：宣稱官方「全面導入」政策</span>
<select id="c2"><option value="">尚未標記</option><option value="source">需要查原始來源</option><option value="scope">需要確認範圍／條件</option><option value="insufficient">目前資料不足，暫無法判斷</option></select></label>
<label class="ctrl"><span>主張 3：宣稱數學成績平均提升 23%</span>
<select id="c3"><option value="">尚未標記</option><option value="source">需要查原始來源</option><option value="scope">需要確認範圍／條件</option><option value="insufficient">目前資料不足，暫無法判斷</option></select></label>
<label class="ctrl"><span>主張 4：引述學者預測五年內取代教師</span>
<select id="c4"><option value="">尚未標記</option><option value="source">需要查原始來源</option><option value="scope">需要確認範圍／條件</option><option value="insufficient">目前資料不足，暫無法判斷</option></select></label>
</div>
<div class="btnrow">
<button class="btn" id="reveal" type="button">紀錄標記並顯示查證清單</button>
<button class="btn ghost" id="resetLab" type="button">重新開始</button>
</div>
<div class="out" id="verdict" aria-live="polite">先替四句示範主張選好要查核的方向，再按「紀錄標記並顯示查證清單」。未完成標記前不會顯示清單。</div>
<div class="metrics" id="metrics"></div>
""",
 js=r"""
var IDS=['c1','c2','c3','c4'];
var LABELS={
  source:'需要查原始來源',
  scope:'需要確認範圍／條件',
  insufficient:'目前資料不足，暫無法判斷'
};
var CHECKLIST=[
  '主張 1｜要查：期刊官網是否存在該篇論文、作者、年份、問卷對象與 87.4% 的分母與定義。',
  '主張 2｜要查：官方新聞稿與公文原文，確認是「試辦計畫」還是「全國全面導入」，以及時程與對象。',
  '主張 3｜要查：出處是哪份研究、樣本數多少、跟哪一組比較、前後測多久，避免只憑百分比下結論。',
  '主張 4｜要查：具名人物是否真實存在、是否有公開原話或訪談脈絡，避免把模糊權威當成證據。'
];
var firstSnapshot=null;
function updateMetrics(){
  var marked=0;
  IDS.forEach(function(id){if(L.s(id))marked++;});
  L.el('metrics').innerHTML=
    L.metric('已標記句數',marked+' / 4 句','逐句拆開看')+
    L.metric('首答紀錄',firstSnapshot?'已鎖定（'+firstSnapshot.at+'）':'尚未送出','送出後改選不覆寫首答')+
    L.metric('自動評分','暫停','本頁未附原始來源，不判真偽')+
    L.metric('查證原則','查得到才算','格式漂亮不算證據');
}
function renderResult(){
  if(!firstSnapshot)return;
  var lines=['已鎖定你的首次標記（之後修改選單不會覆寫這份紀錄）：'];
  IDS.forEach(function(id,i){
    lines.push('・主張 '+(i+1)+'：'+LABELS[firstSnapshot.choices[id]]);
  });
  lines.push('');
  lines.push('查證清單（供人工核對，非自動真偽判定）：');
  CHECKLIST.forEach(function(item){lines.push('・'+item);});
  L.el('verdict').textContent=lines.join('\n');
}
L.el('reveal').addEventListener('click',function(){
  if(firstSnapshot){
    renderResult();
    return;
  }
  var missing=[];
  var firstMissingEl=null;
  IDS.forEach(function(id,i){
    if(!L.s(id)){
      missing.push(i+1);
      if(!firstMissingEl)firstMissingEl=L.el(id);
    }
  });
  if(missing.length){
    L.el('verdict').textContent='尚有未標記的句子（主張 '+missing.join('、')+'），請先補齊再顯示查證清單。';
    if(firstMissingEl)firstMissingEl.focus();
    updateMetrics();
    return;
  }
  var choices={};
  IDS.forEach(function(id){choices[id]=L.s(id);});
  var now=new Date();
  var hh=String(now.getHours()).padStart(2,'0');
  var mm=String(now.getMinutes()).padStart(2,'0');
  firstSnapshot={choices:choices,at:hh+':'+mm};
  IDS.forEach(function(id){L.el(id).disabled=true;});
  L.el('reveal').disabled=true;
  renderResult();
  updateMetrics();
});
L.el('resetLab').addEventListener('click',function(){
  firstSnapshot=null;
  IDS.forEach(function(id){
    var el=L.el(id);
    el.value='';
    el.disabled=false;
  });
  L.el('reveal').disabled=false;
  L.el('verdict').textContent='已清除標記，開啟新回合。請先替四句示範主張選好要查核的方向，再按「紀錄標記並顯示查證清單」。';
  updateMetrics();
  L.el('c1').focus();
});
L.init(updateMetrics);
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
  g.fillStyle='#241533';g.strokeStyle='#241533';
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
  g.strokeStyle='#ddd6fe';g.strokeRect(30,30,300,300);
  var snr=Math.log2(res/4)/4*(1-noise*0.85);
  var confTrue=1/(1+Math.exp(-(snr*5-1.6)));
  var labels=obj==='7'?['7','1','9']:obj==='A'?['A','H','4']:['愛心','蘋果','氣球'];
  var rest=(1-confTrue);
  var probs=[confTrue,rest*0.62,rest*0.38];
  g.font='14px sans-serif';g.textAlign='left';
  probs.forEach(function(p,j){
    var y=70+j*80;
    g.fillStyle='#3b2d5c';g.fillText(labels[j],370,y+5);
    g.fillStyle='#ede9fe';g.fillRect(440,y-16,190,26);
    g.fillStyle=j===0?'#6d28d9':'#d97706';
    g.fillRect(440,y-16,190*p,26);
    g.fillStyle='#241533';g.fillText(L.pct(p,0),440+190*p+8,y+5);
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
    {pts:pCurve,color:'#6d28d9',label:'Precision',lx:0,ly:0},
    {pts:rCurve,color:'#d97706',label:'Recall',lx:100,ly:0}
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
  g.font='30px "Noto Sans TC",sans-serif';g.fillStyle='#241533';g.textAlign='center';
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
    {label:'查證前可信度（先驗）',value:sc.prior*100,max:100,color:'#a78bfa',text:L.pct(sc.prior,0)},
    {label:'查證後可信度',value:cred*100,max:100,color:cred>0.6?'#3d7a3a':(cred<0.3?'#be185d':'#d97706'),text:L.pct(cred,0)}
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
var COLORS5=['#7c3aed','#d97706','#3d7a3a','#be185d','#9333ea'];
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
    {label:'點閱率 CTR',value:ctr*100,max:25,color:'#d97706',text:L.pct(ctr,1)},
    {label:'讀者信任度',value:trust*100,max:100,color:'#6d28d9',text:L.pct(trust,0)},
    {label:'讀完真正理解事實',value:informed*100,max:100,color:'#2e1065',text:L.pct(informed,0)}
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
    g.fillStyle='#3b2d5c';g.font='13px sans-serif';g.textAlign='left';
    g.fillText(title,x0,yBase-h-10);
    var bw=w/slice.length;
    slice.forEach(function(val,i){
      var bh=h*(val-base)/(max-base);
      g.fillStyle='#d97706';
      g.fillRect(x0+i*bw+3,yBase-bh,bw-6,bh);
      g.fillStyle='#6b5b7a';g.textAlign='center';
      g.fillText(labels[i]+'月',x0+i*bw+bw/2,yBase+16);
    });
    g.strokeStyle='#ddd6fe';g.beginPath();g.moveTo(x0,yBase);g.lineTo(x0+w,yBase);g.stroke();
    g.fillStyle='#6b5b7a';g.textAlign='left';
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
    return {x:(x+6)/12,y:(drown[i]+6)/12,c:'#d97706',a:0.65,r:4};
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
    {label:'陽性中真的有病',value:ppv*100,max:100,color:'#be185d',text:L.pct(ppv)},
    {label:'陰性中真的沒病',value:npv*100,max:100,color:'#6d28d9',text:L.pct(npv,2)},
    {label:'檢測標示準確率',value:(sens+spec)/2*100,max:100,color:'#a78bfa',text:L.pct((sens+spec)/2)}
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
      color:i===0?'#d97706':'#7c3aed',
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
<p class="note">員工月薪約 4 萬上下（常態分布），老闆一人薪資是員工中位數的數倍。紅線＝平均、紫線＝中位數。拉高倍數，看平均怎麼飛走、中位數怎麼不動。</p>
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
    g.fillStyle='#7c3aed';
    g.fillRect(Lm+i*bw+1,30+H-bh,bw-2,bh);
  });
  function vline(x,color,label){
    var px=Lm+W*x/maxX;
    g.strokeStyle=color;g.lineWidth=2.5;
    g.beginPath();g.moveTo(px,20);g.lineTo(px,30+H);g.stroke();
    g.fillStyle=color;g.font='13px sans-serif';g.textAlign='center';
    g.fillText(label,Math.min(px,c.width-60),16);
  }
  vline(median,'#6d28d9','中位數 '+L.fmt(median,1)+' 萬');
  vline(mean,'#be185d','平均 '+L.fmt(mean,1)+' 萬');
  g.fillStyle='#6b5b7a';g.textAlign='center';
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
    {label:'資料庫人數（log）',value:Math.log10(pop),max:6,color:'#a78bfa',text:pop.toLocaleString()+' 人'},
    {label:'欄位組合數（log）',value:Math.log10(combos),max:11,color:'#d97706',text:combos.toLocaleString()+' 種'},
    {label:'匿名集合大小',value:Math.min(100,anonSet),max:100,color:anonSet<5?'#be185d':'#6d28d9',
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
    {label:'甲族群核准率',value:a.approve*100,max:100,color:'#6d28d9',text:L.pct(a.approve,0)},
    {label:'乙族群核准率',value:b.approve*100,max:100,color:'#d97706',text:L.pct(b.approve,0)},
    {label:'甲：核准後真還款',value:a.ppv*100,max:100,color:'#6d28d9',text:L.pct(a.ppv,0)},
    {label:'乙：核准後真還款',value:b.ppv*100,max:100,color:'#d97706',text:L.pct(b.ppv,0)},
    {label:'甲：會還卻被拒',value:(1-a.tpr)*100,max:100,color:'#a78bfa',text:L.pct(1-a.tpr,0)},
    {label:'乙：會還卻被拒',value:(1-b.tpr)*100,max:100,color:'#6b5b7a',text:L.pct(1-b.tpr,0)}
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
    {pts:farCurve,color:'#be185d',label:'誤認率 FAR',lx:0,ly:0},
    {pts:frrCurve,color:'#7c3aed',label:'漏認率 FRR',lx:110,ly:0}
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
    {label:'法律風險（簡化模型）',value:legalRisk,max:100,color:'#be185d',text:L.fmt(legalRisk,0)+' / 100'},
    {label:'誠信／標示風險',value:integrityRisk,max:100,color:'#d97706',text:L.fmt(integrityRisk,0)+' / 100'}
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
    {label:'AI 參與程度',value:inv*100,max:100,color:'#7c3aed',text:L.pct(inv,0)},
    {label:'評量目的被取代',value:replaced*100,max:100,color:'#be185d',text:L.pct(replaced,0)},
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
    g.fillStyle='#3b2d5c';g.textAlign='right';
    g.fillText(s.n,Lm-8,y+20);
    g.fillStyle='#ede9fe';g.fillRect(Lm,y,W,24);
    g.fillStyle=i===steps.length-1?'#be185d':'#3d7a3a';
    g.fillRect(Lm+W*start[i]/total,y,W*(s.t+check)/total,24);
    g.fillStyle='#241533';g.textAlign='left';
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
    {label:'一次合格率',value:pass*100,max:100,color:'#6d28d9',text:L.pct(pass,0)},
    {label:'預期來回次數',value:Math.min(rounds,10),max:10,color:'#d97706',text:L.fmt(rounds,1)+' 次'}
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
var COLORS=['#a78bfa','#7c3aed','#6d28d9','#3d7a3a'];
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
    {pts:noCheck,color:'#be185d',label:'無 check',lx:0,ly:0},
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
    {label:'無核准每日期望損失',value:Math.log10(lossNoGate+1),max:7,color:'#be185d',
      text:'NT$ '+Math.round(lossNoGate).toLocaleString()},
    {label:'有核准每日期望損失',value:Math.log10(lossGate+1),max:7,color:'#3d7a3a',
      text:'NT$ '+Math.round(lossGate).toLocaleString()},
    {label:'風險分數',value:riskScore,max:100,color:'#d97706',text:L.fmt(riskScore,0)+' / 100'}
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
 {name:'小模型',price:0.06,latency:0.6,skill:2.2,color:'#a78bfa'},
 {name:'中模型',price:0.45,latency:2.2,skill:3.6,color:'#7c3aed'},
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

# ============ 重要論文脈絡（24 篇，故事先行、白話、非學術站） ============
# 原文連結皆經查證（arXiv / DOI / 會議論文集頁）；圖為自製 inline SVG 示意，不使用論文圖文。
ERAS = [
("源頭", "1950–1999", "#57534e",
"AI 這個詞從哪來？為什麼它兩度被打入冷宮？",
"1956 年一群人在達特茅斯會議替這個領域取名，樂觀到以為一個夏天就能有大突破。接著是通用問題解決器、神經網路的起落、兩次 AI Winter 的經費寒冬，直到 1997 年 Deep Blue 下贏西洋棋王。電腦歷史博物館的一段，但後來的一切都站在這裡。"),
("醞釀", "2000–2011", "#7c6aae",
"機器到底能不能自己從資料裡學？",
"這十多年，神經網路還不是主流，算力與資料都有限。少數研究者先把地基打好：怎麼讓一群弱判斷合起來變強、怎麼讓詞有位置、怎麼把深網路練得動，還有——先準備一座夠大的題庫。後面的爆發，站在這些準備上。"),
("爆發", "2012–2016", "#6d28d9",
"深網路配上大資料與 GPU，會發生什麼事？",
"2012 年影像辨識被深網路大幅領先，整個領域的信心翻轉。接著詞向量、生成對抗、注意力、超深網路與 AlphaGo 接連出現：機器不只會分類，還開始會生成、會對焦、會下棋。"),
("語言", "2017–2020", "#9333ea",
"只靠注意力，能不能把語言學好？",
"Transformer 把注意力變成主架構，預訓練再微調成為常態，模型越做越大、能力出現跳躍。同一時期，批判的聲音也進場：辨識系統對不同人準不準、大模型背後誰在付代價——這條線和技術線一樣重要。"),
("大眾", "2021–2022", "#c026d3",
"AI 怎麼走出實驗室，變成人人能用的工具？",
"圖文對齊、蛋白質結構、聽人話的助理、文字生圖——AI 從「研究成果」變成「日常產品」。能力變強的同時，鸚鵡學舌式的批評提醒大家：會說話，不等於懂意思。"),
("開源、代理與算帳", "2023–", "#be185d",
"模型開放出來之後，誰都能玩，帳怎麼算？",
"開源權重讓中小團隊與學生也能在本機跑大模型，看圖說話的多模態助理跟著普及。對齊方法也變便宜了：不用複雜的強化學習流程，也能教模型偏好哪種回答。開放帶來速度，也帶來新的責任問題。"),
]
ERA = {i: e for i, e in enumerate(ERAS)}

PAPERS = []
def paper(**kw):
    PAPERS.append(kw)

paper(era=1, slug="random-forests", year=2001, nick="為什麼一群笨樹投票，反而更準？",
en="Random Forests", authors="Leo Breiman", venue="Machine Learning 期刊",
url="https://doi.org/10.1023/A:1010933404324", level="入門", icon="trees",
one="很多棵各自有點隨機的決策樹一起投票，往往比一棵精心調好的樹更穩。",
stuck="單一決策樹很容易把訓練資料的怪癖背下來：換一批資料，判斷就翻盤。當年大家想要的是一個不用細調、拿來就能用的強分類器。",
insight="與其養一棵完美的樹，不如種一整片各自看不同資料、問不同問題的樹，再投票。",
metaphor="像班會表決：每個人只看過一部分資訊、立場略有不同，合起來的決定反而比班長一個人拍板更不容易出錯。",
world="隨機森林後來成為表格資料的常備工具，至今仍是很多實務問題的第一個基準。它也留下一個觀念：多個不完美的判斷，只要錯誤不要太同步，合起來可以很可靠。",
labs=["draw-decision-boundary", "feature-selection"])
paper(era=1, slug="neural-language-model", year=2003, nick="詞為什麼要有「位置」？",
en="A Neural Probabilistic Language Model", authors="Yoshua Bengio、Réjean Ducharme、Pascal Vincent、Christian Jauvin",
venue="Journal of Machine Learning Research", url="https://jmlr.csail.mit.edu/papers/volume3/tmp/bengio03a.pdf",
level="進階", icon="dots",
one="讓每個詞變成一串數字座標，意思相近的詞自然靠在一起，模型才學得會沒見過的句子。",
stuck="傳統語言模型數的是「這個詞組出現過幾次」。沒出現過的組合就給零機率，可是語言的組合多到數不完，模型永遠在遇到沒見過的句子。",
insight="先給每個詞一個可學習的位置（向量），再用神經網路預測下一個詞；學位置和學預測同時進行。",
metaphor="像幫全班排座位：個性相近的人坐得近，老師光看座位圖，就能猜誰跟誰會一起行動。",
world="「詞向量」這個想法後來被 word2vec 普及，再一路長成今天所有語言模型的 embedding 層。2003 年這篇證明了：神經網路學語言，可以贏過當時的統計方法。",
labs=["next-token-prediction", "token-cost"])
paper(era=1, slug="reducing-dimensionality-2006", year=2006, nick="深網路為什麼以前練不動？",
en="Reducing the Dimensionality of Data with Neural Networks",
authors="Geoffrey E. Hinton、Ruslan R. Salakhutdinov", venue="Science 期刊",
url="https://doi.org/10.1126/science.1127647", level="進階", icon="funnel",
one="先一層一層預訓練，再整體微調，深層神經網路終於練得起來。",
stuck="多層神經網路的想法早就有了，但層數一深就練不動：訊號傳到前面幾層幾乎消失，網路學不到東西。很多人因此放棄深網路。",
insight="先教網路把資料壓縮成短碼、再還原回來（自動編碼器），用這種逐層預訓練給深網路一個好的起點。",
metaphor="像學鋼琴先練音階再彈整首曲子：先把每一層的基本功練好，合起來才不會垮。",
world="這篇常被視為深度學習重新出發的訊號之一。它的重要性不在壓縮本身，而是證明了「深」這條路走得通——後來方法換了，信心留下來了。",
labs=["feature-selection", "resolution-recognition"])
paper(era=1, slug="imagenet", year=2009, nick="為什麼先蓋題庫，比發明模型重要？",
en="ImageNet: A Large-Scale Hierarchical Image Database",
authors="Jia Deng、Wei Dong、Richard Socher、Li-Jia Li、Kai Li、Li Fei-Fei",
venue="CVPR 2009", url="https://doi.org/10.1109/CVPR.2009.5206848", level="入門", icon="grid",
one="沒有新模型，先花大力氣蒐集並標好上百萬張圖片——資料本身就是貢獻。",
stuck="影像辨識的研究各用各的小資料集，幾千張圖就發論文。模型在小題庫上看起來很準，遇到真實世界的雜亂照片就垮，也沒人知道到底進步了多少。",
insight="用網路圖片加群眾標註，做出規模大一個量級、分類有階層的影像資料庫，並辦公開競賽讓所有人用同一把尺量。",
metaphor="像先蓋一座全國統一的考場、印好題庫，再邀所有補習班來考試——誰的方法好，成績單說話。",
world="ImageNet 競賽成了 2010 年代影像研究的擂台，2012 年 AlexNet 就是在這裡大幅領先。先有大題庫，才量得出大進步，這個順序很重要。",
labs=["training-data-bias", "label-noise"])
paper(era=2, slug="alexnet", year=2012, nick="2012 年，機器看圖為什麼突然大躍進？",
en="ImageNet Classification with Deep Convolutional Neural Networks",
authors="Alex Krizhevsky、Ilya Sutskever、Geoffrey E. Hinton", venue="NeurIPS 2012",
url="https://papers.nips.cc/paper/4824-imagenet-classification-with-deep-convolutional-neural-networks",
level="入門", icon="layers",
one="大資料＋GPU＋深卷積網路，在影像競賽把錯誤率一次壓低一大截。",
stuck="影像辨識長期靠人工設計特徵：專家先想好「邊、角、紋理怎麼量」，模型再分類。進步一年擠一點，大家以為這就是天花板。",
insight="不手工設計特徵，讓深卷積網路自己從上百萬張圖裡學，並用 GPU 把訓練算力拉上來。",
metaphor="像與其教學生背一百條辨認鳥類的口訣，不如給他看一百萬張鳥的照片，讓他自己長出眼力。",
world="2012 年競賽的差距大到讓整個領域轉向：研究經費、人才與 GPU 採購都跟著改。深度學習從「少數人的堅持」變成主流，這一仗是轉捩點。",
labs=["resolution-recognition", "training-data-bias"])
paper(era=2, slug="word2vec", year=2013, nick="詞義為什麼能變成方向？",
en="Efficient Estimation of Word Representations in Vector Space",
authors="Tomas Mikolov、Kai Chen、Greg Corrado、Jeffrey Dean", venue="ICLR 2013（arXiv 2013）",
url="https://arxiv.org/abs/1301.3781", level="入門", icon="arrow",
one="用簡單快速的方法把詞變成向量，意思的關係變成空間裡的方向。",
stuck="2003 年的詞向量想法很好，但訓練慢、難普及。大家需要一個便宜到能在普通電腦上、對著海量文字跑完的方法。",
insight="把任務簡化成「用周邊詞猜中心詞」之類的小遊戲，模型被迫把常一起出現的詞放得近。",
metaphor="像看一個人的朋友圈猜他的個性：常跟「海邊、游泳、貝殼」一起出現的詞，多半跟夏天有關。",
world="word2vec 讓 embedding 變成日常工具，搜尋、推薦、翻譯都用上。它也示範了：方法夠簡單夠快，影響力可以比複雜方法更大。",
labs=["next-token-prediction", "token-cost"])
paper(era=2, slug="gan", year=2014, nick="造假者和鑑定師對練，會發生什麼事？",
en="Generative Adversarial Networks",
authors="Ian J. Goodfellow 等", venue="NeurIPS 2014（arXiv 2014）",
url="https://arxiv.org/abs/1406.2661", level="進階", icon="versus",
one="一個網路負責造假、一個負責抓假，互相逼對方變強。",
stuck="讓模型「生成」像真的資料很難：直接教它背分佈的數學太複雜，生成的東西總是糊糊的、不像樣。",
insight="不直接定義什麼叫像，把問題變成對抗遊戲：生成器想騙過判別器，判別器想抓出假貨，兩邊一起進步。",
metaphor="像假鈔集團和驗鈔員互相進化：驗鈔員越厲害，假鈔就做得越真；假鈔越真，驗鈔員被迫再升級。",
world="GAN 讓影像生成第一次看起來像回事，後來的人臉生成、影像修復都受它影響。它也提前示警：造假的成本會越來越低，查證要跟上。",
labs=["deepfake-verification", "hallucination-check"])
paper(era=2, slug="attention-bahdanau", year=2014, nick="翻譯時，機器為什麼要回頭看？",
en="Neural Machine Translation by Jointly Learning to Align and Translate",
authors="Dzmitry Bahdanau、Kyunghyun Cho、Yoshua Bengio", venue="ICLR 2015（arXiv 2014）",
url="https://arxiv.org/abs/1409.0473", level="進階", icon="focus",
one="翻譯每個詞時，讓模型自己決定要回頭看原文的哪幾個詞。",
stuck="當時的翻譯模型要把整句原文壓成一串固定長度的數字，再從這串數字翻出譯文。句子一長，開頭的資訊就被擠掉，翻譯開始漏東漏西。",
insight="不要只靠壓縮後的那一串數字；每翻一個詞，就即時計算原文每個位置該看多重，動態組出需要的資訊。",
metaphor="像同聲傳譯員邊聽邊翻，眼睛隨時掃回講稿的對應段落，而不是先把整篇背下來再開口。",
world="這就是注意力機制的起點。三年後 Transformer 把它放大成整個架構，今天的大型語言模型，骨子裡還是這個「回頭看」的動作。",
labs=["context-window", "next-token-prediction"])
paper(era=2, slug="resnet", year=2015, nick="網路越深為什麼反而越差？給它一條捷徑呢？",
en="Deep Residual Learning for Image Recognition",
authors="Kaiming He、Xiangyu Zhang、Shaoqing Ren、Jian Sun", venue="CVPR 2016（arXiv 2015）",
url="https://arxiv.org/abs/1512.03385", level="進階", icon="shortcut",
one="每層只學「要改多少」，原來的訊號走捷徑直達，深到上百層也練得動。",
stuck="網路越深理論上越強，實際上卻越練越差——不是過擬合，是連訓練本身都失敗。加層數反而退步，讓人不敢再深下去。",
insight="在每組層旁邊加一條捷徑把輸入直接送到輸出，層只要學修正量；學不好時至少能學成「不修正」，不會比淺網路差。",
metaphor="像改作文：與其整篇重寫，不如在原稿上用紅筆改幾處。原稿走捷徑保留下來，修改只負責變好。",
world="ResNet 讓上百層的網路成為常態，捷徑（殘差連接）後來進了 Transformer 與幾乎所有深模型。它解決的是「深」本身的訓練問題。",
labs=["overfitting", "draw-decision-boundary"])
paper(era=2, slug="alphago", year=2016, nick="機器為什麼下得贏圍棋高手？",
en="Mastering the Game of Go with Deep Neural Networks and Tree Search",
authors="David Silver 等（Google DeepMind）", venue="Nature 期刊",
url="https://doi.org/10.1038/nature16961", level="入門", icon="board",
one="深網路學棋感、搜尋算後續，合起來擊敗職業棋手。",
stuck="圍棋的可能局面多到無法硬算，專家普遍認為機器要贏職業棋手還要很多年。傳統搜尋加人工評估函數，在圍棋上一直差一截。",
insight="用深網路同時學兩件事：這盤棋誰佔優（價值）、下一步大概下哪（策略），再用樹搜尋把兩者結合起來推演。",
metaphor="像一位棋手同時有直覺和計算：直覺先挑出值得看的幾手，計算再往深處驗證，而不是每手都算到底。",
world="2016 年對李世乭的五番棋讓全世界看見 AI 的進展，圍棋界的下法也被重新檢視。它示範了深學習加搜尋的組合，後來延伸到更多決策問題。",
labs=["agent-loop", "tool-selection"])
paper(era=3, slug="transformer", year=2017, nick="為什麼機器突然讀得懂長文章？",
en="Attention Is All You Need",
authors="Ashish Vaswani 等", venue="NeurIPS 2017（arXiv 2017）",
url="https://arxiv.org/abs/1706.03762", level="進階", icon="focus",
one="拿掉循序處理，整句話同時互相對焦，訓練快得多、也放大得起來。",
stuck="處理語言的主流模型要一個詞一個詞依序讀，慢，而且長距離的關係容易遺失。想用更多算力平行加速，架構本身卻卡住。",
insight="只用注意力：每個詞直接和句中所有詞計算關聯，全部位置可以同時處理。",
metaphor="像開會時全桌人同時聽見彼此，而不是傳話筒一個一個傳——誰跟誰有關，一眼掃完。",
world="Transformer 成為之後幾乎所有大型語言模型的骨架，也擴散到影像與多模態。標題說「注意力就夠了」，後來的發展大致站在這句話上。",
labs=["context-window", "next-token-prediction"])
paper(era=3, slug="bert", year=2018, nick="先讀遍天下，再學專長——為什麼有效？",
en="BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding",
authors="Jacob Devlin、Ming-Wei Chang、Kenton Lee、Kristina Toutanova",
venue="NAACL-HLT 2019（arXiv 2018）", url="https://arxiv.org/abs/1810.04805",
level="進階", icon="book",
one="先用遮字填空讓模型讀大量文字打底，再針對任務微調，一招通吃很多語言任務。",
stuck="每個語言任務都要從零訓練一個模型，標註資料又少又貴。模型學到的語言知識沒辦法在任務之間共用。",
insight="預訓練階段遮住一些詞讓模型猜，逼它同時看左右文理解語意；之後每個任務只要在這個底子上微調。",
metaphor="像先讓學生廣泛閱讀打好語文底子，之後考閱讀測驗、寫摘要、改錯字，都不用從認字教起。",
world="「預訓練＋微調」成為語言模型的標準流程，搜尋引擎也用上 BERT 理解查詢。後來的 GPT 路線不同，但打底再專精的觀念是共通的。",
labs=["next-token-prediction", "search-ranking"])
paper(era=3, slug="gender-shades", year=2018, nick="為什麼人臉辨識對某些人不公平？",
en="Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification",
authors="Joy Buolamwini、Timnit Gebru", venue="FAccT 2018（PMLR 論文集）",
url="https://proceedings.mlr.press/v81/buolamwini18a.html", level="入門", icon="faces",
one="商用性別分類系統對深膚色女性的錯誤率，遠高於淺膚色男性——平均準確率把這件事藏起來了。",
stuck="廠商宣稱系統「準確率很高」，但沒人公開檢查：對誰準、對誰不準？測試資料本身如果偏向某一群人，成績單就看不出問題。",
insight="自己建立膚色與性別交叉分組的測試集，逐組量錯誤率，差距就現形了。",
metaphor="像藥廠只公布平均療效，卻不說對某個族群幾乎無效——平均數可以把傷害藏得很好。",
world="這篇是批判線的代表：它逼產業正視訓練資料與測試資料的代表性，之後多家廠商改進並公開分組成績。提醒讀者：看到準確率，先問「對誰的準確率」。",
labs=["face-recognition-threshold", "fairness-metrics"])
paper(era=3, slug="scaling-laws", year=2020, nick="模型變大，變強多少能先算出來嗎？",
en="Scaling Laws for Neural Language Models",
authors="Jared Kaplan 等", venue="arXiv 2020",
url="https://arxiv.org/abs/2001.08361", level="進階", icon="curve",
one="模型、資料、算力變大時，語言模型的表現以可預測的規律變好。",
stuck="做大模型像下注：花十倍的錢訓練，會好多少？沒人說得準，預算決策只能靠感覺。",
insight="系統地量測不同規模下的表現，發現誤差隨規模平滑下降，規律穩定到可以外推預測。",
metaphor="像知道跑者每多練一個月能快幾秒，教練就能排訓練計畫，而不是盲目加量。",
world="這條規律讓「把模型做大」從賭注變成工程決策，也點燃了算力競賽。後來研究修正了配比（資料要跟著變多），但可預測性這個核心留了下來。",
labs=["cost-speed-quality", "token-cost"])
paper(era=3, slug="gpt3", year=2020, nick="給幾個例子，AI 為什麼就會做新任務？",
en="Language Models are Few-Shot Learners",
authors="Tom B. Brown 等", venue="NeurIPS 2020（arXiv 2020）",
url="https://arxiv.org/abs/2005.14165", level="入門", icon="chat",
one="模型大到一個程度後，只要在 prompt 裡給幾個例子，它就能做沒專門訓練過的任務。",
stuck="過去要模型做新任務，就得蒐集標註資料重新微調。任務千百種，逐一微調的成本高到不切實際。",
insight="把模型放大到前所未有的規模後發現：任務說明和範例直接寫進輸入裡，模型就能照著做，不必更新參數。",
metaphor="像一位讀過很多書的助理：不用送他去上課，你示範兩次格式，他就照著辦。",
world="GPT-3 讓「寫 prompt」變成一種技能，也讓大眾第一次摸到大型語言模型的能力與毛病：會接話、會犯錯、需要查證。後來的聊天助理站在這條路上。",
labs=["prompt-specificity", "temperature-sampling"])
paper(era=3, slug="ddpm", year=2020, nick="從一團噪點，怎麼洗出一張圖？",
en="Denoising Diffusion Probabilistic Models",
authors="Jonathan Ho、Ajay Jain、Pieter Abbeel", venue="NeurIPS 2020（arXiv 2020）",
url="https://arxiv.org/abs/2006.11239", level="進階", icon="noise",
one="先學會一步步把圖弄糊，再反過來一步步去噪，噪點就能洗成一張圖。",
stuck="GAN 生成的圖好但訓練不穩、容易只生成少數幾種樣子。大家想要訓練穩定、品質又好的生成方法。",
insight="把生成拆成很多小步：每一步只去掉一點點噪點，模型學這個小任務學得很穩，串起來就從純噪點走到完整圖片。",
metaphor="像修復一張被雪花干擾的照片：一次清一點、清很多次，最後畫面浮現出來。",
world="擴散成為影像生成的主流路線，後來的文字生圖工具多半建立在它之上。代價是生成要跑很多步，速度與成本變成新的課題。",
labs=["deepfake-verification", "resolution-recognition"])
paper(era=4, slug="clip", year=2021, nick="圖和文為什麼能放進同一個座標系？",
en="Learning Transferable Visual Models From Natural Language Supervision",
authors="Alec Radford 等", venue="ICML 2021（arXiv 2021）",
url="https://arxiv.org/abs/2103.00020", level="進階", icon="align",
one="用網路上圖文成對的資料訓練，讓圖片和文字落進同一個座標系。",
stuck="影像模型要認新類別就得蒐集標註圖重訓；人類用一句話就能描述新東西，模型卻被固定類別綁死。",
insight="拿大量「圖片＋說明文字」配對來學對齊：配對的圖文拉近、不配對的推遠。之後給文字描述，就能找圖、分類沒訓練過的類別。",
metaphor="像圖書館員把每張照片和它的說明卡放在同一個櫃子裡，之後你念說明，他就抽得出照片。",
world="CLIP 成為多模態的基礎零件：文字生圖用它理解 prompt，看圖說話的模型用它當眼睛。它也提醒：網路資料的偏見會一起被學進去。",
labs=["resolution-recognition", "search-ranking"])
paper(era=4, slug="alphafold2", year=2021, nick="蛋白質的形狀，為什麼 AI 猜得出來？",
en="Highly Accurate Protein Structure Prediction with AlphaFold",
authors="John Jumper 等（DeepMind）", venue="Nature 期刊",
url="https://doi.org/10.1038/s41586-021-03819-2", level="入門", icon="fold",
one="給蛋白質的胺基酸序列，模型預測出它的三維形狀，準到接近實驗量測。",
stuck="蛋白質的功能取決於摺成的形狀，但用實驗解一個結構可能要花上數月到數年。序列資料很多，結構資料很少，生物學被這道牆擋了五十年。",
insight="把注意力架構用在序列與結構的關係上，讓模型從已知結構與演化資訊中，學會推測形狀。",
metaphor="像只看一條項鍊的珠子順序，就猜出它打結後的三維形狀——而且猜得跟實測幾乎一樣。",
world="AlphaFold2 之後，預測結構大量公開，藥物與生物研究的工作方式被改寫。它示範了 AI 在科學問題上的價值，也示範了驗證的重要：成績是在公開競賽與實驗對照下成立的。",
labs=["data-leakage", "hallucination-check"])
paper(era=4, slug="stochastic-parrots", year=2021, nick="會說話，為什麼不等於懂？",
en="On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?",
authors="Emily M. Bender、Timnit Gebru、Angelina McMillan-Major、Shmargaret Shmitchell",
venue="FAccT 2021（ACM）", url="https://doi.org/10.1145/3442188.3445922", level="入門", icon="parrot",
one="大型語言模型像鸚鵡學舌：拼湊看過的語言形式，卻沒有在指涉任何意義——而代價由誰付，要算清楚。",
stuck="模型越做越大，討論卻多半只談能力。訓練的能源與金錢成本、資料裡的偏見、被流利文字誤導的風險，缺乏系統性的檢視。",
insight="把問題攤開來算：資料從哪來、代表誰、成本多少、流利的輸出如何讓人高估理解。這篇不提出新模型，提出的是算帳的方法。",
metaphor="鸚鵡能把「我愛你」說得字正腔圓，但你不會因此相信它懂愛——流利和理解是兩回事。",
world="「隨機鸚鵡」成為討論語言模型時繞不開的詞，也引發產業內的公開爭議。提醒讀者：用得越順手，越要記得它是在接話，不是在負責。",
labs=["hallucination-check", "training-data-bias"])
paper(era=4, slug="instructgpt", year=2022, nick="AI 很會接話，為什麼還要教它聽人話？",
en="Training Language Models to Follow Instructions with Human Feedback",
authors="Long Ouyang 等", venue="NeurIPS 2022（arXiv 2022）",
url="https://arxiv.org/abs/2203.02155", level="進階", icon="thumbs",
one="用人類對回答的排序來微調模型，模型變得更聽指令、更少胡言亂語。",
stuck="GPT-3 很會接話，但不聽話：你問問題，它可能續寫更多問題；你給指令，它可能答非所問。能力有了，行為卻不合用。",
insight="先收集人類示範的回答微調，再讓人類替多個回答排序、訓練獎勵模型，用強化學習把模型往「人偏好的回答」推。",
metaphor="像訓練客服人員：先看範例，再由主管逐通電話打分數，久了就知道什麼樣的回答才算幫上忙。",
world="這套人類回饋流程成為聊天助理的標準配備。它的限制也很清楚：人類排序的品質與偏見，會直接變成模型的行為。",
labs=["human-approval-gates", "prompt-specificity"])
paper(era=4, slug="latent-diffusion", year=2022, nick="文字生圖為什麼突然跑得起、玩得起？",
en="High-Resolution Image Synthesis with Latent Diffusion Models",
authors="Robin Rombach、Andreas Blattmann、Dominik Lorenz、Patrick Esser、Björn Ommer",
venue="CVPR 2022（arXiv 2021）", url="https://arxiv.org/abs/2112.10752",
level="進階", icon="noise",
one="先把圖壓縮到小得多的潛在空間再做擴散，文字生圖便宜到一般人跑得起。",
stuck="擴散模型品質好，但直接在高解析度像素上一步步去噪，算力貴到只有大公司玩得起。",
insight="先用自動編碼器把圖壓成精簡的潛在表示，擴散在小空間裡進行，最後再解碼回圖片；文字條件也接進來引導生成。",
metaphor="像先把大行李壓縮打包再搬運，到目的地再打開——搬的過程輕鬆很多，東西還是一樣的。",
world="這條路線後來成為 Stable Diffusion 等工具的基礎，文字生圖從實驗室走進大眾電腦。便宜也帶來濫用問題：假圖的生產成本一起降下來了。",
labs=["deepfake-verification", "copyright-citation"])
paper(era=5, slug="llama", year=2023, nick="權重公開之後，發生了什麼事？",
en="LLaMA: Open and Efficient Foundation Language Models",
authors="Hugo Touvron 等（Meta）", venue="arXiv 2023",
url="https://arxiv.org/abs/2302.13971", level="進階", icon="open",
one="用公開資料訓練、把權重釋出給研究社群，中小模型也能打得有聲有色。",
stuck="最強的語言模型都在大公司手裡，外界只能透過 API 使用，無法檢視、無法在本機跑、研究也受制於人。",
insight="證明用公開資料、把訓練配比調好，較小的模型可以達到過去大模型的表現，並把權重開放出來。",
metaphor="像把食譜和半成品一起公開：各家廚房都能接著改良，進步的速度突然變快。",
world="權重釋出後，開源社群在幾個月內長出大量衍生模型與工具，本機跑大模型變成常態。開放的另一面是濫用防線變薄，這個帳至今還在算。",
labs=["cost-speed-quality", "token-cost"])
paper(era=5, slug="llava", year=2023, nick="語言模型為什麼能看圖說話？",
en="Visual Instruction Tuning",
authors="Haotian Liu、Chunyuan Li、Qingyang Wu、Yong Jae Lee", venue="NeurIPS 2023（arXiv 2023）",
url="https://arxiv.org/abs/2304.08485", level="進階", icon="eye",
one="把視覺編碼器接到語言模型上，用合成的看圖問答資料教它看圖聊天。",
stuck="語言模型看不見圖，視覺模型不會聊天。兩邊都很強，卻沒有便宜的方法把它們接起來並教會它回答關於圖片的問題。",
insight="用 CLIP 當眼睛、把影像特徵投影進語言模型的空間，再用 GPT-4 產生的看圖問答資料做指令微調。",
metaphor="像幫一位很會說話的人配上眼鏡，再陪他練習描述眼前的東西，練久了就能看圖回答。",
world="LLaVA 示範了多模態助理的平民化路線，之後開源看圖模型大量出現。看得見不等於看得準：細節誤認與幻覺，是這類模型要持續查證的地方。",
labs=["resolution-recognition", "ocr-degradation"])
paper(era=5, slug="dpo", year=2023, nick="教 AI 偏好好回答，為什麼不用繞遠路？",
en="Direct Preference Optimization: Your Language Model Is Secretly a Reward Model",
authors="Rafael Rafailov、Archit Sharma、Eric Mitchell、Stefano Ermon、Christopher D. Manning、Chelsea Finn",
venue="NeurIPS 2023（arXiv 2023）", url="https://arxiv.org/abs/2305.18290",
level="進階", icon="thumbs",
one="直接用「哪個回答比較好」的配對資料微調模型，跳過獎勵模型與強化學習的複雜流程。",
stuck="InstructGPT 的人類回饋流程有效但工程繁重：要訓練獎勵模型、跑強化學習、調一堆參數，中小團隊難以複製。",
insight="在數學上證明：偏好配對可以直接寫成一個簡單的訓練目標，模型本身就內含獎勵的角色。",
metaphor="像教學生寫作：不用先訓練一位評分老師再讓學生猜老師喜好，直接拿好壞兩篇對照著改就好。",
world="DPO 讓對齊微調變成一般團隊做得起的事，開源模型的品質因此快速提升。它依賴的仍是偏好資料的品質——資料偏，模型就偏。",
labs=["human-approval-gates", "spec-acceptance"])

# 現象節點（問題驅動，論文只是路標）
paper(era=4, slug="when-multilingual", year=2022, nick="AI 什麼時候開始講全世界的語言？",
 en="NLLB-200（2022-07-06）→ ChatGPT 多語言｜路標：mT5（2020）",
 authors="Meta 官方公告 New AI Model Translates 200 Languages",
 venue="Meta", url="https://about.fb.com/news/2022/07/new-meta-ai-model-translates-200-languages-making-technology-more-accessible/",
 level="入門", icon="dots",
 one="2022 年一個模型就能在 200 種語言之間直接翻譯；同年底 ChatGPT 讓中文使用者直接開口問。",
 stuck="網路上的 AI 資料以英文為主，小語言幾乎沒人做翻譯工具。中文使用者也常要先把問題翻成英文，AI 才答得好。",
 insight="2022 年 7 月 6 日 Meta 發表 NLLB-200，單一模型翻譯 200 種語言（含 55 種非洲語言），品質比先前技術平均高 44%，而且不用先繞道英文。同年 11 月 ChatGPT 上線，中文直接問就能答——多語言從研究成果變成日常感受。",
 metaphor="像櫃檯突然配了一位通曉 200 種語言的翻譯員：你用母語說話，他用母語回你，中間不用再過一手英文。",
 world="語言門檻下降，知識與工具第一次大規模跨過英文牆。但小語言的資料仍少、錯誤仍多，翻譯品質的差距還在——「不落下任何語言」是目標，不是已完成。",
 labs=["token-cost", "context-window"])
paper(era=4, slug="when-ai-listening", year=2022, nick="AI 什麼時候開始聽得懂人話？",
 en="Whisper（2022-09-21 開源）→ GPT-4o 即時語音（2024）",
 authors="OpenAI 官方公告 Introducing Whisper",
 venue="OpenAI", url="https://openai.com/index/whisper/",
 level="入門", icon="curve",
 one="2022 年 Whisper 用 68 萬小時網路語音練出耐吵、耐口音的耳朵，語音轉文字變成免費工具。",
 stuck="語音辨識以前很挑環境：安靜房間、標準腔調才準，換個口音或背景有電視就垮，每種語言還要另外訓練。",
 insight="2022 年 9 月 21 日 OpenAI 開源 Whisper：用網路上 68 萬小時「語音＋字幕」配對訓練（含 96 種非英文語言約 11.7 萬小時），一個模型同時做辨識、翻譯、判斷語言。資料不完美但夠多，耳朵因此耐操。2024 年 GPT-4o 再把聽、想、說合成即時語音對話。",
 metaphor="像一位在菜市場長大的聽寫員：環境再吵、口音再重，他大多聽得懂，還能順手翻成英文。",
 world="逐字稿、字幕、會議紀錄的成本直接掉下來，聽障者與跨語言溝通都受惠。提醒：Whisper 偶爾會在靜音處「幻聽」出不存在的句子，重要紀錄仍要人工核對。",
 labs=["speech-noise", "hallucination-check"])
paper(era=4, slug="why-chatgpt", year=2022, nick="為什麼 ChatGPT 讓大家覺得這麼厲害？",
 en="ChatGPT（2022-11-30 上線）｜路標：GPT-3、InstructGPT", authors="OpenAI 官方公告 Introducing ChatGPT",
 venue="OpenAI", url="https://openai.com/index/chatgpt/", level="入門", icon="chat",
 one="不是單一發明：大模型規模＋指令微調＋聊天介面，把能力變成人人打開就能用。",
 stuck="2022 年之前，大型語言模型已經很強，但一般人摸不到：要用 API、要會寫程式，模型還常常答非所問。能力在實驗室裡，感受不到。",
 insight="三件事疊在一起：模型夠大（GPT-3 路線）、用人類回饋教它聽指令（InstructGPT 路線）、再套上人人都會用的聊天視窗免費開放。",
 metaphor="像一台性能很好的引擎終於裝上方向盤和座椅：引擎早就有了，整台車能開上路，大家才驚呼。",
 world="2022 年 11 月 30 日上線後，ChatGPT 幾天內湧入大量使用者，AI 從科技新聞變成日常話題。厲害的感受來自「第一次親手用到」，也來自它真的會犯錯——查證變成全民課題。",
 labs=["prompt-specificity", "hallucination-check"])
paper(era=4, slug="why-ai-art-boom", year=2022, nick="為什麼 AI 畫圖突然爆紅？",
 en="Stable Diffusion / Midjourney（2022）｜路標：CLIP、潛在擴散", authors="Stability AI 等公開釋出",
 venue="產品現象", url="https://arxiv.org/abs/2112.10752", level="入門", icon="noise",
 one="打一句話就生圖、模型又能下載回家跑，畫圖第一次變成人人能玩的即時玩具。",
 stuck="文字生圖以前又慢又貴，品質也不穩，一般人只能看示範影片。想自己玩，得有大公司的算力。",
 insight="潛在擴散把生成成本壓下來，CLIP 讓模型聽得懂文字描述；開源權重釋出後，社群在幾個月內做出大量工具與玩法。",
 metaphor="像相機從暗房搬進手機：不是攝影原理變了，是成本和門檻一起掉下來，人人開始拍。",
 world="2022 年下半年，AI 圖像在社群洗版，插畫與設計行業首當其衝，版權與假圖問題跟著浮上檯面。爆紅的原因一半是技術，一半是「我也能玩」。",
 labs=["deepfake-verification", "copyright-citation"])
paper(era=5, slug="why-hallucination", year=2023, nick="為什麼 AI 會一本正經胡說八道？",
 en="幻覺現象｜路標：隨機鸚鵡、GPT-3", authors="現象整理（路標論文見頁尾）",
 venue="科普節點", url="https://doi.org/10.1145/3442188.3445922", level="入門", icon="parrot",
 one="它被訓練成「接出最像樣的下一句」，不是「說出查證過的事實」，流利和正確是兩回事。",
 stuck="ChatGPT 普及後，大家發現它會編造不存在的論文、法條與人名，而且語氣跟說真話時一模一樣。為什麼越流利反而越危險？",
 insight="語言模型的目標是預測下一個詞，讓文字看起來合理；它沒有內建的查證步驟。格式越完整（作者、年份、頁碼），越容易讓人放下戒心。",
 metaphor="像一位口才極好的即興演員：台詞接得天衣無縫，但你不能拿他的即興台詞當新聞稿。",
 world="幻覺讓「查證」成為使用 AI 的基本功：引用要查得到、數字要對得上。檢索增強、人類回饋都在緩解它，但目前沒有任何方法保證零幻覺。",
 labs=["hallucination-check", "next-token-prediction"])
paper(era=5, slug="why-open-source-fast", year=2023, nick="為什麼開源模型追這麼快？",
 en="LLaMA 之後（2023）｜路標：LLaMA、DPO", authors="Meta 等公開權重與社群",
 venue="產品現象", url="https://arxiv.org/abs/2302.13971", level="入門", icon="open",
 one="權重一公開，全球社群同時接力改良；加上對齊方法變便宜，差距以月為單位縮小。",
 stuck="2023 年初，最強模型都在大公司手裡，外界以為開源至少落後好幾年，追不上。",
 insight="LLaMA 權重釋出後，微調工具、量化壓縮、便宜的對齊方法（DPO）接連出現；中小模型在很多任務上夠用，成本還低得多。",
 metaphor="像食譜公開後，全世界的廚房同時試做改良：原創者的領先還在，但家常版很快就到處都是。",
 world="開源讓學生與中小團隊能在本機跑模型、自己掌控資料。另一面是濫用防線變薄、安全責任分散，這筆帳至今還在算。",
 labs=["cost-speed-quality", "token-cost"])
paper(era=5, slug="when-ai-agents", year=2023, nick="什麼時候大家開始談 AI 代理？",
 en="AutoGPT / BabyAGI（2023-03）→ MCP（2024-11-25）｜路標：ReAct（2022）",
 authors="Anthropic 官方公告 Introducing the Model Context Protocol 等",
 venue="Anthropic／開源社群", url="https://www.anthropic.com/news/model-context-protocol",
 level="入門", icon="focus",
 one="2023 年春天 AutoGPT 帶起話題但多半是玩具；工具呼叫與 MCP 標準化後，代理才慢慢變實用。",
 stuck="聊天機器人只會說不會做：查不了即時資料、操作不了軟體。大家想要的是能自己拆任務、用工具、把事做完的 AI。",
 insight="路線分三步：2022 年 ReAct 論文提出「想一步、做一步、看結果」的迴圈；2023 年 3 月 BabyAGI 與 AutoGPT 把迴圈做成開源玩具引爆話題，同年 6 月 OpenAI 推出 function calling 讓模型穩定呼叫工具；2024 年 11 月 25 日 Anthropic 推出 MCP，把連接工具與資料的方法標準化。",
 metaphor="像助理從「只會出主意」進化到「有鑰匙、有電話、能自己跑流程」——關鍵不只是聰明，還要有標準化的工具接口。",
 world="之後電腦操作與 coding agent 逐漸實用化，代理從演示變成工作流的一部分。風險也同步放大：能做事的 AI，更需要權限閘門與人工核准。",
 labs=["agent-loop", "human-approval-gates"])

paper(era=4, slug="when-ai-coding", year=2021, nick="AI 什麼時候開始會寫程式？",
 en="Muse（2021-06-29 預覽）｜路標：Codex、GPT-3",
 authors="GitHub 官方公告 Introducing GitHub Copilot: your AI pair programmer",
 venue="GitHub／OpenAI", url="https://github.blog/news-insights/product-news/introducing-github-copilot-ai-pair-programmer/",
 level="入門", icon="chat",
 one="2021 年起，AI 坐在編輯器裡幫你補完下一行、甚至整個函式——寫程式從打字變成審稿。",
 stuck="寫程式最花時間的常常不是想邏輯，而是查語法、抄樣板、記 API。以前的自動完成只會補單字，補不了「意圖」。",
 insight="GitHub 與 OpenAI 在 2021 年 6 月 29 日推出 Copilot 預覽，背後是讀過大量公開程式碼的 Codex 模型：你寫註解或函式名，它猜你要的整段程式。Codex 在 HumanEval 測驗一次答對約 28.8%（GPT-3 是 0%）。2022 年 6 月 21 日 Copilot 正式上市。",
 metaphor="像一位坐在旁邊的搭檔：你說「這裡要把名單排序」，他先寫一版給你，你改兩行就能用。",
 world="程式設計的工作型態被改寫：產出變快，但看懂、測試、負責的人還是你。AI 寫的程式也會錯、也可能抄到不該抄的，審稿能力變得比打字速度重要。",
 labs=["spec-acceptance", "prompt-specificity"])
paper(era=5, slug="when-long-context", year=2024, nick="AI 什麼時候開始一次讀完整本書？",
 en="Gemini 1.5 Pro（2024-02-15，100 萬 token）｜路標：GPT-4 Turbo 128K（2023）",
 authors="Google 官方部落格 Introducing Gemini 1.5",
 venue="Google", url="https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/",
 level="入門", icon="layers",
 one="2024 年模型一次能讀進約 70 萬個英文單字——整本書、整個程式專案、一小時影片一起問。",
 stuck="早期聊天 AI 的「桌面」很小：對話長一點就忘記開頭，文件要切成小塊分段餵，答案拼不起來。",
 insight="上下文長度一路放大：2023 年底 128K token 已是主流，2024 年 2 月 15 日 Google Gemini 1.5 Pro 把上限推到 100 萬 token（約 70 萬個英文單字、3 萬行程式或 1 小時影片），藏在百萬字裡的一句話找得到約 99%。",
 metaphor="像桌面從一張 A4 紙換成整面牆：所有資料同時攤開，問題可以跨文件問，不用一頁一頁翻給他看。",
 world="長文件問答、整庫程式理解、長影片摘要變成日常。但讀得下不等於讀得準，塞越多雜訊答案越容易偏，挑資料的功夫還在人身上。",
 labs=["context-window", "token-cost"])
paper(era=5, slug="when-ai-video", year=2024, nick="AI 什麼時候開始會拍影片？",
 en="Sora（2024-02-15 發表，2024-12-09 上市）｜路標：擴散模型、Transformer",
 authors="OpenAI 技術報告 Video generation models as world simulators",
 venue="OpenAI", url="https://openai.com/index/video-generation-models-as-world-simulators/",
 level="入門", icon="noise",
 one="2024 年打一句話，AI 就能生出長達一分鐘、鏡頭會動的影片——拍片門檻第一次掉到打字。",
 stuck="文字生圖 2022 年就爆紅，但影片難得多：人物要前後一致、動作要連貫、鏡頭移動還不能穿幫，早期 AI 影片像融化的夢。",
 insight="2024 年 2 月 15 日 OpenAI 發表 Sora，用擴散加 Transformer 處理「時空切塊」，能生出最長約一分鐘的影片；同年 12 月 9 日 Sora Turbo 正式給付費使用者。OpenAI 稱這是邁向「世界模擬器」的一步，但也明說物理與因果仍常出錯（咬過的餅乾沒有咬痕）。",
 metaphor="像一位沒睡醒的攝影師：畫面漂亮、鏡頭流暢，但仔細看，手指數量和物理規則偶爾對不上。",
 world="廣告、短影音、教學示範的製作成本被改寫，假影片的門檻也一起掉下來。看影片先問來源，從此是基本功。",
 labs=["deepfake-verification", "resolution-recognition"])
paper(era=5, slug="when-edge-ai", year=2024, nick="AI 什麼時候小到能跑進手機？",
 en="Phi-3 mini（2024-04-23）＋ Apple Intelligence（2024-06-10）",
 authors="Microsoft Phi-3 技術報告（arXiv:2404.14219）",
 venue="Microsoft／Apple", url="https://arxiv.org/abs/2404.14219",
 level="入門", icon="grid",
 one="2024 年 38 億參數的小模型能在手機上離線跑，AI 從雲端機房搬進口袋與邊緣裝置。",
 stuck="大模型又大又耗電，只能住在雲端機房：沒網路就不能用，資料還要送出去，機器人與工廠設備等不起來回傳輸。",
 insight="2024 年 4 月 Microsoft 的 Phi-3 mini 只有 38 億參數，量化後約 1.8GB，在 iPhone 14 上離線每秒生成 12 個 token 以上，品質接近大它許多的模型；同年 6 月 Apple Intelligence 把約 30 億參數模型放進 iPhone 本機。關鍵是訓練資料挑得精，不是模型堆得大。",
 metaphor="像把百科全書濃縮成一本口袋手冊：查不了所有事，但常見問題翻開就有，不用打電話回總部。",
 world="手機、筆電、Jetson 這類邊緣裝置開始本機跑 AI：快、省電、資料不出門。代價是小模型知識與推理有限，難題仍要交給雲端大模型——大小分工成為常態。",
 labs=["cost-speed-quality", "token-cost"])
paper(era=5, slug="when-reasoning", year=2024, nick="AI 什麼時候學會想久一點再回答？",
 en="OpenAI o1（2024-09-12）｜路標：思維鏈（2022）",
 authors="OpenAI 官方公告 Learning to reason with LLMs",
 venue="OpenAI", url="https://openai.com/index/learning-to-reason-with-llms/",
 level="入門", icon="funnel",
 one="2024 年 o1 學會先在心裡打草稿、檢查、換方法再回答，數學競賽答對率從約一成跳到七成多。",
 stuck="聊天 AI 回答快得像反射：簡單問題沒問題，遇到多步驟數學、程式除錯，常常第一步就錯、後面全錯，還講得很有自信。",
 insight="2024 年 9 月 12 日 OpenAI 推出 o1，用強化學習訓練模型在回答前產生長長的內部思維鏈：拆步驟、發現錯誤、換策略。美國數學競賽 AIME 2024，GPT-4o 平均答對約 12%，o1 約 74%（OpenAI 公布數字）。",
 metaphor="像學生從「舉手搶答」變成「先在草稿紙算完再舉手」：慢一點，但難題答對率完全不同。",
 world="推理模型讓 AI 在數學、程式、科學分析上跨了一大步，也開啟「想越久越準」的新競賽。提醒：想很久不等於想得對，草稿再長，結論仍要驗證。",
 labs=["task-decomposition", "hallucination-check"])
paper(era=5, slug="when-computer-use", year=2024, nick="AI 什麼時候開始能操作我們的電腦？",
 en="Claude computer use（2024-10-22）→ Project Mariner（2024-12-11）→ OpenAI Operator（2025-01-23）",
 authors="Anthropic 官方公告 Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku",
 venue="Anthropic／Google／OpenAI", url="https://www.anthropic.com/news/3-5-models-and-computer-use",
 level="入門", icon="cursor",
 one="2024 年 10 月起，AI 開始像人一樣看螢幕、動滑鼠、打鍵盤——不用專用接口，靠像素操作。",
 stuck="AI 再聰明，也只能在聊天視窗裡說話。想讓它填表、訂票、整理檔案，每個軟體都要另外做專用接口，沒接上的就用不了。",
 insight="原理是一個迴圈：截圖給模型看、判斷下一步、移動滑鼠點擊或打字、再截圖確認。2024 年 10 月 22 日 Anthropic 讓 Claude 3.5 Sonnet 公開測試 computer use，是第一個能這樣操作桌面的主流模型（OSWorld 測驗 14.9%）；同年 12 月 Google Project Mariner、2025 年 1 月 OpenAI Operator 把同樣的本事搬進瀏覽器（Operator 在 OSWorld 達 38.1%，人類約 72%）。",
 metaphor="像一位坐在你電腦前的新助理：他看得懂螢幕、用得了滑鼠鍵盤，但動作慢、偶爾點錯，付款和登入這種事你還是得自己來。",
 world="電腦操作讓代理從「會呼叫工具」變成「能用任何給人用的軟體」，自動化第一次不需要軟體配合。代價是慢、會點錯、可能被網頁內容騙，所以付款、登入、送出這類動作，仍要人確認把關。",
 labs=["agent-loop", "human-approval-gates"])
paper(era=5, slug="when-deep-research", year=2025, nick="AI 什麼時候開始會自己做研究？",
 en="OpenAI deep research（2025-02-02）｜路標：o1 推理、代理迴圈",
 authors="OpenAI 官方公告 Introducing deep research",
 venue="OpenAI", url="https://openai.com/index/introducing-deep-research/",
 level="入門", icon="focus",
 one="2025 年起，給 AI 一個問題，它自己上網查幾百個來源、花 5 到 30 分鐘寫成附引用的報告。",
 stuck="查資料最花時間的是來回：搜尋、開頁、比對、發現矛盾再重查。聊天 AI 只能即問即答，複雜問題的功課還是人在做。",
 insight="2025 年 2 月 2 日 OpenAI 推出 deep research：推理模型加上瀏覽工具，自己規劃搜尋、讀網頁與 PDF、交叉比對，最後產出分析師等級的報告，一次約 5 到 30 分鐘。推理、工具、代理三條線在這裡合流。",
 metaphor="像交代一位研究助理：「去把這件事查清楚」——他自己跑圖書館、做筆記，回來交一份有出處的報告，而不是一句話。",
 world="知識工作的起點被改寫：人從「自己查」變成「出題＋審報告」。報告寫得再完整，引用的來源仍可能被誤讀，關鍵結論要點開原文核對。",
 labs=["search-ranking", "agent-loop"])
paper(era=5, slug="when-world-model", year=2025, nick="AI 什麼時候開始在腦中模擬整個世界？",
 en="World Models（2018）→ JEPA（2023）→ Genie 3（2025-08-05）",
 authors="Google DeepMind 官方部落格 Genie 3: A new frontier for world models",
 venue="Google DeepMind", url="https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/",
 level="進階", icon="eye",
 one="從預測下一個字，走向預測「我往前走，世界會變怎樣」——2025 年已能即時生成可走動的世界，但還在路上。",
 stuck="語言模型預測的是文字，影片模型預測的是畫面；但要讓 AI 在真實世界行動（機器人、自動駕駛），它需要在腦中先演練：這樣做，後果是什麼？",
 insight="2018 年 Ha 與 Schmidhuber 的 World Models 論文提出讓代理在自己學到的「夢境」裡訓練；2023 年 LeCun 推動 JEPA，主張預測抽象表徵而非每個像素；2024 年 Sora 被稱為 world simulator 引發爭論；2025 年 8 月 5 日 DeepMind 的 Genie 3 能即時（720p、每秒 24 格）生成可走動、能維持數分鐘一致性的互動世界。",
 metaphor="像飛行員的模擬艙：先在假世界裡練到熟，再上真飛機。只是現在的模擬艙，物理規則還偶爾寫錯。",
 world="世界模型被視為機器人與具身 AI 的關鍵拼圖：能在想像中試錯，就不必在現實中付學費。誠實說：目前只能維持數分鐘、物理不完美，這條路還沒走完，不是已完成的能力。",
 labs=["agent-loop", "resolution-recognition"])
paper(era=5, slug="why-nano-banana", year=2025, nick="為什麼 Google Nano Banana 改圖這麼厲害？",
 en="Nano Banana（Gemini 2.5 Flash Image，2025-08-26）｜路標：CLIP、擴散、多模態",
 authors="Google 官方部落格 Nano Banana: Image editing in Google Gemini gets a major upgrade",
 venue="Google", url="https://blog.google/products-and-platforms/products/gemini/updated-image-editing-model/",
 level="入門", icon="eye",
 one="生圖和改圖長在同一個多模態模型裡：聽得懂指令、記得住人物長相、能一輪一輪接著改。",
 stuck="早期的文字生圖像開盲盒：改一個地方、整張圖重抽，人物每次長得不一樣，想微調幾乎不可能。",
 insight="Gemini 的原生影像生成與編輯把理解與生成放在一起：模型同時看懂原圖與文字指令，特別加強角色一致性，支援多圖合成與多輪編輯。Google 於 2025 年 8 月 26 日在 Gemini app 推出 Nano Banana（技術名 Gemini 2.5 Flash Image），之後還有 Pro 等新版本。",
 metaphor="像一位記得住模特兒長相的修圖師：你說「換背景、保留本人」，他改的是背景，不是把人也換掉。",
 world="改圖門檻掉下來，創作與惡搞同時變容易。Google 表示 Gemini app 生成或編輯的圖片帶有可見浮水印與 SynthID 數位浮水印——看圖先問來源，變得更重要。",
 labs=["deepfake-verification", "resolution-recognition"])

paper(era=0, slug="dartmouth-1956", year=1956, nick="「AI」這個詞，是誰在什麼時候取的？",
en="Dartmouth Workshop：Artificial Intelligence 一詞誕生", authors="John McCarthy、Marvin Minsky、Nathaniel Rochester、Claude Shannon 等",
venue="達特茅斯學院暑期研討會（1956 年夏）", url="https://en.wikipedia.org/wiki/Dartmouth_workshop",
level="入門", icon="spark",
one="1956 年夏天，幾位學者在達特茅斯開了兩個月的會，替這個新領域取了名：Artificial Intelligence。",
stuck="在此之前，研究者用的是「自動機」「複雜資訊處理」等各說各話的名字。John McCarthy 在 1955 年的提案裡創造了 artificial intelligence 這個詞，想把「讓機器表現出智慧」變成一個正式的研究題目。",
insight="會議本身沒有做出驚天動地的機器，重要的是命名與集結：它讓一群人相信「智慧可以被描述、被模擬」，並把這個信念變成一個學門。樂觀程度現在看很驚人——提案認為一個夏天、十個人，就能在這幾個問題上取得重大進展。",
metaphor="像幫一個還沒出生的孩子先取好名字、辦好戶口：名字有了，人就會聚過來，故事才開始。",
world="達特茅斯會議被視為 AI 的誕生日。後來的起起落落——兩次 AI Winter、深度學習爆發——都在這個名字底下發生。知道起點，才看得懂為什麼這門學問總在「馬上就要成了」和「被打入冷宮」之間擺盪。",
labs=["agent-loop", "next-token-prediction"])
paper(era=0, slug="general-problem-solver", year=1957, nick="第一個想「什麼問題都能解」的程式，長什麼樣？",
en="General Problem Solver（GPS）", authors="Allen Newell、Herbert A. Simon、J. C. Shaw",
venue="RAND／卡內基理工學院", url="https://en.wikipedia.org/wiki/General_Problem_Solver",
level="進階", icon="maze",
one="GPS 不專解某一種題：給它目標與現況的差距，它就自己找能縮小差距的步驟。",
stuck="早期的程式都是一題一解法。Newell 與 Simon 想問更大的問題：人解題時用的那套通用方法——比較現況與目標、找差異、挑能減少差異的動作——能不能寫成程式，拿去解各種問題？",
insight="手段—目的分析（means-ends analysis）：不斷問「我在哪、目標在哪、差在哪、哪個操作能縮小這個差」，差太大就先設子目標。這套迴圈後來出現在無數規劃與搜尋系統裡。",
metaphor="像搬家時的大方向感：先把東西全搬進新家（大目標），再逐間整理（子目標），每一步都朝「跟理想狀態的差距變小」走。",
world="GPS 證明了符號推理可以解邏輯與謎題，但也很快撞牆：真實世界的問題差距沒那麼好定義。今天的 AI 代理在拆任務、設子目標時，用的仍是這個老想法的新版本。",
labs=["task-decomposition", "agent-loop"])
paper(era=0, slug="ai-winter", year=1974, nick="AI 為什麼兩度被打入冷宮？",
en="AI Winter：1974 與 1987 年的兩次寒冬", authors="Lighthill Report（1973，英國）；專家系統泡沫破裂（1980 年代末）",
venue="AI 史", url="https://en.wikipedia.org/wiki/AI_winter",
level="入門", icon="snow",
one="承諾開太滿、成果跟不上，經費就被抽走——AI 史上發生過兩次，整整凍了十幾年。",
stuck="1960 年代的樂觀預言（幾年內機器翻譯、通用智慧）一一落空。1973 年英國的 Lighthill 報告直言 AI 沒兌現承諾，政府大幅削減經費；1980 年代專家系統熱潮再起，但系統脆弱、維護昂貴，1987 年專用硬體市場崩盤，第二次寒冬來臨。",
insight="寒冬的教訓不是「AI 不行」，而是「承諾要跟證據走」。每次回暖，都靠新的實證結果（而不是新的口號）把經費與人才拉回來。",
metaphor="像一家餐廳開幕前吹噓米其林三星，客人來了發現菜還沒做好——不是廚藝沒救，是期待管理失敗，之後好幾年沒人敢投資。",
world="理解 AI Winter，就理解今天為什麼要看證據：benchmark、實測、限制條件寫清楚。這也是本站每個節點都附來源、標未確認的原因——歷史教過我們，話說太滿的代價。",
labs=["hallucination-check", "spec-acceptance"])
paper(era=0, slug="deep-blue", year=1997, nick="機器下贏西洋棋王，靠的是智慧還是蠻力？",
en="IBM Deep Blue vs Garry Kasparov（1997）", authors="IBM Deep Blue 團隊",
venue="1997 年 5 月，紐約六局賽", url="https://en.wikipedia.org/wiki/Deep_Blue_versus_Garry_Kasparov",
level="入門", icon="board",
one="Deep Blue 以 3.5 比 2.5 擊敗世界冠軍 Kasparov，靠的是專用晶片的海量搜尋，不是學習。",
stuck="西洋棋的局面分支太多，通用電腦算不完。IBM 的做法是把棋步搜尋做進專用晶片，每秒評估約 2 億個局面，再加上棋手們手工調校的評估函數。",
insight="這是「工程蠻力＋領域知識」的勝利：不學習、不理解，純粹算得比人快、看得比人遠。它證明在規則清楚、能搜尋的問題上，機器可以贏人類冠軍——但換個遊戲就要重做一台。",
metaphor="像一位把所有棋譜都背下來、計算快如閃電的選手：贏得堂堂正正，但你問他為什麼這樣下，他答不出來。",
world="Deep Blue 是 Perception AI 之前的高峰，也劃出界線：搜尋能贏棋盤，贏不了需要感知與學習的真實世界。二十年後 AlphaGo 用學習補上這一課，路線完全不同。",
labs=["agent-loop", "cost-speed-quality"])
paper(era=1, slug="how-ai-learns", year=2000, nick="AI 到底怎麼學？五種學法一次看懂",
en="監督式／非監督／半監督／強化／模仿學習", authors="機器學習基本分類（教科書概念）",
venue="概念節點", url="https://en.wikipedia.org/wiki/Machine_learning",
level="入門", icon="school",
one="有答案可對照、沒答案自己找規律、邊做邊被獎懲、看示範學——AI 的學法就這幾大類。",
stuck="新聞裡的「AI 學習」好像什麼都能學，但學法不同、需要的資料完全不同：有些要大量人工標註，有些要能試錯的環境，有些只要示範。分不清，就分不清一個 AI 系統的成本與限制在哪。",
insight="監督式：給題目＋標準答案（垃圾郵件分類）。非監督：只給資料，自己分群找結構（顧客分群）。半監督：少量答案＋大量無標資料一起用。強化學習：做動作、拿獎懲回饋，學長期策略（下棋、機器人）。模仿學習：看專家示範照著做（機器人學抓取）。",
metaphor="監督式像有解答的習題本；非監督像把一箱照片自己分類；強化學習像訓練狗狗，作對給零食；模仿學習像跟著師傅看他怎麼做菜。",
world="今天的大模型是混血：先非監督式預訓練讀遍天下，再監督式微調學聽話，最後用強化學習式的回饋對齊偏好。看懂五種學法，就看懂一個 AI 產品背後在燒什麼資料。",
labs=["label-noise", "training-data-bias"])
paper(era=2, slug="vae", year=2013, nick="把圖片壓成一團機率，再抽樣生新圖？",
en="Auto-Encoding Variational Bayes（VAE）", authors="Diederik P. Kingma、Max Welling",
venue="ICLR 2014（arXiv 2013）", url="https://arxiv.org/abs/1312.6114",
level="進階", icon="funnel",
one="VAE 把每張圖壓成「一小團可能的位置」，從那團裡抽樣，就能生出沒見過的新圖。",
stuck="生成模型想學「資料長什麼樣」，但直接描述分佈太難。2013 年前後，生成這條線需要一個能訓練、能抽樣、數學上站得住的方法。",
insight="編碼器不輸出一個點，而輸出一團機率（平均＋範圍）；解碼器從團裡抽一個點還原。訓練同時逼還原要像、那團分布要規整，於是整個空間變得可以抽樣生成。",
metaphor="像把每張臉記成「大概在這區、誤差這麼大」，之後在這一區隨機指一個位置，就能畫出一張似曾相識的新臉。",
world="VAE 與隔年的 GAN 是生成模型的雙子星：VAE 穩定但糊、GAN 銳利但難訓。後來的擴散模型與多模態生成，都站在這兩條線的肩膀上；生成模型演進圖上，2014 年的 VAE 與 GAN 是起點。",
labs=["resolution-recognition", "feature-selection"])
paper(era=2, slug="perception-ai", year=2015, nick="機器看圖，分三種任務：是什麼、在哪、邊界在哪？",
en="Perception AI：分類／偵測／分割（YOLO、Mask R-CNN、SAM）", authors="Joseph Redmon 等（YOLO, 2015）；Kaiming He 等（Mask R-CNN, 2017）；Meta（SAM, 2023）",
venue="CVPR 等", url="https://arxiv.org/abs/1506.02640",
level="入門", icon="boxes",
one="圖像分類回答「這是什麼」，物件偵測回答「在哪」，圖像分割回答「邊界到哪」——Perception AI 的三件基本功。",
stuck="AlexNet 證明機器能認圖，但真實應用要更多：自駕車要知道行人在哪、工廠檢測要知道瑕疵的形狀。只給一個標籤，遠遠不夠。",
insight="YOLO（2015）把偵測變成一次看完直接出框，快到能即時跑；Mask R-CNN（2017）在框之外再描出每個物件的像素邊界；SAM（2023）更進一步，點一下就分割，幾乎不用重新訓練。",
metaphor="分類像看照片說「有貓」；偵測像用手指圈出「貓在這」；分割像沿著貓的輪廓剪下來，一根毛都不多。",
world="這是黃仁勳曲線的第一段 Perception AI：語音辨識、推薦、醫療影像都屬這類「感知」能力。自駕車、機器人要往 Physical AI 走，感知是地基——看不準，後面全免談。",
labs=["face-recognition-threshold", "resolution-recognition"])
paper(era=3, slug="alphazero", year=2017, nick="不看人類棋譜，機器能自己學會下棋嗎？",
en="Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm（AlphaZero）",
authors="David Silver 等（Google DeepMind）", venue="Science 2018（arXiv 2017）",
url="https://arxiv.org/abs/1712.01815", level="進階", icon="board",
one="AlphaZero 只給規則、完全自我對弈，幾小時就超越 AlphaGo，還順便攻下西洋棋與將棋。",
stuck="AlphaGo 學了大量人類棋譜，有人問：人類經驗會不會反而是天花板？如果機器只靠自己試錯，能走多遠？",
insight="同一個演算法、零人類資料：自己跟自己下、贏的走法被強化，棋力就這樣螺旋上升。一個方法通吃圍棋、西洋棋、將棋，證明強化學習加搜尋是通用配方。",
metaphor="像一個小孩不看任何教學，自己跟自己下幾百萬盤，硬是練成世界冠軍——還順便把另外兩種棋也練到頂。",
world="AlphaZero 把強化學習的名聲推到最高點，也讓人看清邊界：棋盤規則清楚、勝負明確，自我對弈才成立。真實世界沒有這麼乾淨的獎勵，這正是 Physical AI 難的地方。",
labs=["agent-loop", "task-decomposition"])
paper(era=3, slug="gpt1", year=2018, nick="GPT 的第一代，長什麼樣？",
en="Improving Language Understanding by Generative Pre-Training（GPT-1）",
authors="Alec Radford、Karthik Narasimhan、Tim Salimans、Ilya Sutskever", venue="OpenAI 技術報告 2018",
url="https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf",
level="進階", icon="chat",
one="GPT-1 證明了配方：先用生成式預訓練讀大量文字，再微調做任務——後來的 GPT 全是這條線放大。",
stuck="2018 年 BERT 與 GPT 同年出現，路線不同：BERT 遮字填空、雙向理解；GPT 由左到右預測下一個詞、單向生成。當時沒人確定哪條會贏。",
insight="生成式預訓練（generative pre-training）就是 GPT 名字的由來：先學「接話」這個通用能力，任務來了再微調。模型只有 1.17 億參數，在今天看小得可愛。",
metaphor="像先讓學生大量閱讀、學會把句子接下去，之後考什麼題型都先有語感打底。",
world="生成模型演進圖上，2017 Transformer、2018 GPT 被特別框起來不是沒道理：架構加配方在此定型，之後的 GPT-2、3、ChatGPT 都是規模與對齊的競賽。",
labs=["next-token-prediction", "prompt-specificity"])
paper(era=5, slug="ai-watermark", year=2023, nick="AI 生成的圖，怎麼標記、怎麼驗證？",
en="SynthID 與 AI 浮水印", authors="Google DeepMind（SynthID，2023 年 8 月發表）",
venue="Google DeepMind", url="https://deepmind.google/technologies/synthid/",
level="入門", icon="stamp",
one="浮水印把「這是 AI 生成的」訊號藏進像素／聲音／文字裡，人眼看不出，偵測器讀得到。",
stuck="生成內容氾濫後，「這張圖是真的嗎」變成日常問題。只靠肉眼與常識不夠，需要生成當下就埋入、可驗證的標記。",
insight="SynthID 在生成時把不可見的訊號寫進內容：圖片改像素的細微分佈、文字調整選詞機率。之後用偵測器讀回訊號，判斷是否由該系統生成。Nano Banana 等 Gemini 生成圖就帶 SynthID 加可見浮水印。",
metaphor="像鈔票裡的安全線：平常看不出來，拿專用燈一照就現形——前提是鈔票印的時候有放進去。",
world="限制也要講清楚：沒埋浮水印的生成器驗不出來、強力裁切改圖會削弱訊號、浮水印證明「來源」不證明「內容真假」。它是查證工具之一，不是真相保證書。",
labs=["deepfake-verification", "hallucination-check"])
paper(era=5, slug="sota-astra-pen", year=2026, nick="只看筆桿傾斜，AI 能猜出你在寫什麼字？",
en="GPT-6.3 Astra 筆桿判字示範（2026 年 12 月，社群實測）",
authors="社群使用者示範與第三方實測（非官方 benchmark）",
venue="2026-12-11 GPT-6.3 Astra 發表後社群示範", url="https://maxintel.org/astra-viral-osint-demos-tested-2026.html",
level="入門", icon="pen",
one="把紙與筆尖遮住、只拍手與筆桿，最新多模態模型能從傾斜軌跡與摩擦聲反推寫了什麼——多數是社群示範，未經獨立實驗室驗證。",
stuck="2026 年 12 月 GPT-6.3 Astra 發表後，網路上出現一波「間諜電影」式示範：遮住紙面猜手寫字、聽鍵盤聲猜按鍵。問題是：這是真能力，還是挑過的影片？",
insight="原理不玄：筆桿角度變化能反推筆尖軌跡，摩擦聲能判斷筆尖何時觸紙，再加上語言模型猜最可能的詞。第三方實測（2026-12-17）用 12 段遮住筆尖的影片測試，Astra 全對、開源工具 PenReader 對一半；但原始示範多為單支自選影片、無成功率統計，獨立驗證仍不足。",
metaphor="像隔著門聽腳步聲猜誰走過去：線索一直都在，只是以前沒人（也沒機器）能同時聽這麼細、算這麼快。",
world="這類 SOTA 示範的正確讀法：能力方向是真的（多模態感知越來越細），數字要打折（示範不等於 benchmark）。同時它也是隱私提醒——你以為沒拍到的東西，模型可能推得出來。",
labs=["deepfake-verification", "speech-noise"])

# ============ 模板與產出 ============
FAVICON_TAG = """<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%234c1d95'/%3E%3Ccircle cx='22' cy='40' r='6' fill='%23fbbf24'/%3E%3Ccircle cx='34' cy='22' r='6' fill='%23fff'/%3E%3Ccircle cx='46' cy='38' r='6' fill='%23fbbf24'/%3E%3Cpath d='M22 40L34 22L46 38' stroke='%23fff' stroke-width='3' fill='none'/%3E%3C/svg%3E">"""

SITES_NAV = """<a class="skip-link" href="#main">跳到主要內容</a>
<header class="topbar"><nav aria-label="CAVEDU 系列網站">
<span class="brand">CAVEDU Playground</span>
<a href="https://cavedunissin.github.io/cavedu-steam-playground/">STEAM</a>
<a href="https://cavedunissin.github.io/cavedu-physical-ai-playground/">Physical AI</a>
<a href="__HOME__" aria-current="page">AI 素養</a>
<a href="https://cavedunissin.github.io/cavedu-maker-playground/">Maker</a>
<a href="https://cavedunissin.github.io/cavedu-ai-game-playground/">AI Game</a>
<a href="https://cavedunissin.github.io/cavedu-music-playground/">Music</a>
</nav></header>"""

def _isvg(paths):
    return ('<svg viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="2.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + paths + '</svg>')

SLUG_ICONS = {
    "training-data-bias": _isvg('<rect x="8" y="10" width="12" height="28" rx="2" fill="#fbbf24" stroke="none"/><rect x="26" y="26" width="12" height="12" rx="2"/><path d="M6 40h36"/>'),
    "draw-decision-boundary": _isvg('<circle cx="14" cy="34" r="4.5" fill="#fbbf24" stroke="none"/><circle cx="22" cy="18" r="4.5" fill="#fff" stroke="none"/><circle cx="35" cy="30" r="4.5" fill="#fbbf24" stroke="none"/><path d="M8 10L40 40"/>'),
    "overfitting": _isvg('<path d="M8 36c6-20 10-4 16-18s10 14 16-6"/><path d="M8 34Q24 22 40 14" stroke="#fbbf24" stroke-dasharray="4 3"/>'),
    "feature-selection": _isvg('<circle cx="16" cy="24" r="7"/><rect x="27" y="17" width="13" height="14" rx="2" stroke="#fbbf24"/>'),
    "label-noise": _isvg('<path d="M10 14h16l12 12-14 14-14-12z"/><path d="M22 20l8 8M30 20l-8 8" stroke="#fbbf24"/>'),
    "data-leakage": _isvg('<path d="M10 10h28l-10 14v12l-8 4V24z"/><circle cx="34" cy="34" r="4" fill="#fbbf24" stroke="none"/>'),
    "next-token-prediction": _isvg('<rect x="6" y="16" width="10" height="16" rx="3"/><rect x="19" y="16" width="10" height="16" rx="3"/><rect x="32" y="16" width="10" height="16" rx="3" stroke="#fbbf24" stroke-dasharray="3 2"/>'),
    "temperature-sampling": _isvg('<path d="M24 8v22"/><circle cx="24" cy="35" r="7" fill="#fbbf24" stroke="none"/><path d="M20 12v18a8 8 0 1 0 8 0V12a4 4 0 0 0-8 0z"/>'),
    "token-cost": _isvg('<rect x="8" y="14" width="14" height="20" rx="3"/><rect x="26" y="14" width="14" height="20" rx="3" stroke="#fbbf24"/><path d="M24 8v32" stroke-dasharray="3 3"/>'),
    "context-window": _isvg('<rect x="6" y="14" width="36" height="20" rx="4"/><path d="M14 21h12M14 27h20" stroke="#fbbf24"/><path d="M36 10v28"/>'),
    "prompt-specificity": _isvg('<circle cx="24" cy="24" r="14"/><circle cx="24" cy="24" r="6" fill="#fbbf24" stroke="none"/><path d="M24 6v5M24 37v5M6 24h5M37 24h5"/>'),
    "hallucination-check": _isvg('<circle cx="20" cy="20" r="11"/><path d="M28 28l11 11"/><path d="M16 17a4 4 0 0 1 7 2c0 2-3 3-3 5" stroke="#fbbf24"/>'),
    "resolution-recognition": _isvg('<rect x="8" y="8" width="14" height="14" rx="2"/><rect x="26" y="8" width="14" height="14" rx="2" fill="#fbbf24" stroke="none"/><rect x="8" y="26" width="14" height="14" rx="2" fill="#fff" stroke="none"/><rect x="26" y="26" width="14" height="14" rx="2"/>'),
    "precision-recall-threshold": _isvg('<path d="M8 36h32M24 10v28" stroke="#fbbf24"/><path d="M10 34c4-18 24-18 28 0"/>'),
    "speech-noise": _isvg('<rect x="19" y="8" width="10" height="18" rx="5"/><path d="M13 22a11 11 0 0 0 22 0M24 33v7M17 40h14"/><path d="M8 16v8M40 14v12" stroke="#fbbf24"/>'),
    "ocr-degradation": _isvg('<path d="M8 14V8h6M34 8h6v6M8 34v6h6M34 40h6v-6"/><path d="M17 31l7-16 7 16M19 26h10" stroke="#fbbf24"/>'),
    "deepfake-verification": _isvg('<path d="M24 6l14 6v11c0 10-6 16-14 19-8-3-14-9-14-19V12z"/><circle cx="24" cy="21" r="4" stroke="#fbbf24"/><path d="M17 32c2-4 12-4 14 0"/>'),
    "recommender-bubble": _isvg('<circle cx="24" cy="24" r="15" stroke-dasharray="4 3"/><circle cx="24" cy="24" r="7" fill="#fbbf24" stroke="none"/><circle cx="38" cy="14" r="3.5" fill="#fff" stroke="none"/>'),
    "headline-spin": _isvg('<path d="M10 22l22-10v24L10 26z"/><path d="M36 16l4-3M36 24h5M36 32l4 3" stroke="#fbbf24"/>'),
    "chart-deception": _isvg('<path d="M8 38h32"/><rect x="11" y="24" width="7" height="14"/><rect x="21" y="18" width="7" height="20"/><rect x="31" y="10" width="7" height="28" fill="#fbbf24" stroke="none"/>'),
    "correlation-causation": _isvg('<circle cx="24" cy="12" r="5" fill="#fbbf24" stroke="none"/><circle cx="12" cy="34" r="5"/><circle cx="36" cy="34" r="5"/><path d="M21 16l-6 13M27 16l6 13"/>'),
    "bayes-base-rate": _isvg('<rect x="8" y="8" width="32" height="32" rx="4"/><path d="M24 8v32M8 24h32"/><rect x="11" y="11" width="10" height="10" fill="#fbbf24" stroke="none"/>'),
    "search-ranking": _isvg('<path d="M10 14h24M10 24h18M10 34h12"/><circle cx="36" cy="24" r="5" stroke="#fbbf24"/><path d="M36 19v10"/>'),
    "mean-median": _isvg('<path d="M8 28h32M24 12v26M16 38h16"/><circle cx="14" cy="22" r="4"/><circle cx="36" cy="16" r="5" fill="#fbbf24" stroke="none"/>'),
    "quasi-identifier": _isvg('<circle cx="18" cy="18" r="8"/><circle cx="30" cy="18" r="8"/><circle cx="24" cy="30" r="8"/><circle cx="24" cy="22" r="3.5" fill="#fbbf24" stroke="none"/>'),
    "fairness-metrics": _isvg('<path d="M24 10v28M12 16h24M16 38h16"/><path d="M12 16l-5 10h10zM36 16l-5 10h10z" stroke="#fbbf24"/>'),
    "face-recognition-threshold": _isvg('<circle cx="24" cy="20" r="7"/><path d="M12 38c2-7 22-7 24 0"/><path d="M8 26h32" stroke="#fbbf24" stroke-dasharray="3 3"/>'),
    "copyright-citation": _isvg('<circle cx="24" cy="24" r="15"/><path d="M28 18a7 7 0 1 0 0 12" stroke="#fbbf24"/>'),
    "academic-integrity": _isvg('<path d="M6 20l18-8 18 8-18 8z"/><path d="M13 24v10c0 4 22 4 22 0V24"/><path d="M38 22v12" stroke="#fbbf24"/>'),
    "phishing-red-flags": _isvg('<path d="M24 8v22a6 6 0 0 1-12 0"/><path d="M28 14h12l-3 5 3 5H28z" fill="#fbbf24" stroke="none"/>'),
    "task-decomposition": _isvg('<rect x="17" y="8" width="14" height="8" rx="2"/><rect x="7" y="30" width="12" height="8" rx="2" stroke="#fbbf24"/><rect x="29" y="30" width="12" height="8" rx="2" stroke="#fbbf24"/><path d="M24 16v6M13 22h22M13 22v8M35 22v8"/>'),
    "spec-acceptance": _isvg('<rect x="10" y="8" width="28" height="32" rx="4"/><path d="M17 18l3 3 7-7M17 29l3 3 7-7" stroke="#fbbf24"/>'),
    "tool-selection": _isvg('<path d="M28 10a8 8 0 0 0-9 10L10 29l5 5 9-9a8 8 0 0 0 10-9l-4 4-3-3z"/><circle cx="34" cy="34" r="5" stroke="#fbbf24"/>'),
    "agent-loop": _isvg('<path d="M12 20a13 13 0 0 1 22-4l3-4M36 28a13 13 0 0 1-22 4l-3 4"/><circle cx="24" cy="24" r="4" fill="#fbbf24" stroke="none"/>'),
    "human-approval-gates": _isvg('<path d="M10 38V14M38 38V14M10 22h28" stroke="#fbbf24"/><circle cx="24" cy="14" r="4"/><path d="M19 32l4 4 7-7"/>'),
    "cost-speed-quality": _isvg('<path d="M24 10L9 36h30z"/><circle cx="24" cy="10" r="3.5" fill="#fbbf24" stroke="none"/><circle cx="9" cy="36" r="3.5" fill="#fff" stroke="none"/><circle cx="39" cy="36" r="3.5" fill="#fff" stroke="none"/>'),
}

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CAVEDU AI Literacy Playground｜看懂 AI、查證 AI、安全地用 AI</title>
<meta name="description" content="__LAB_COUNT__ 個互動 lab＋__PAPER_COUNT__ 個 AI 脈絡節點：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用。不需帳號、不需 API Key，瀏覽器打開就能玩。">
<meta property="og:type" content="website">
<meta property="og:title" content="CAVEDU AI Literacy Playground｜看懂 AI、查證 AI、安全地用 AI">
<meta property="og:description" content="__LAB_COUNT__ 個互動 lab＋__PAPER_COUNT__ 個 AI 脈絡節點，瀏覽器打開就能玩，不需帳號與 API Key。">
""" + FAVICON_TAG + """
<link rel="stylesheet" href="assets/lab.css?v=1">
</head>
<body id="top">
__TOPBAR__
<main id="main" class="wrap">
<section class="hero" aria-labelledby="hero-title">
<div class="hero-grid">
<div>
<p class="kicker">CAVEDU PLAYGROUND · 免費開源互動教具</p>
<h1 id="hero-title"><span class="en-badge">AI Literacy</span><br>看懂 AI、查證 AI、安全地用 AI</h1>
<p class="lead">每個 lab 動手調參數、即時看數字，親手打破一個常見 AI 誤解。</p>
<div class="audience-row" aria-label="適用對象">
<span class="audience-pill">學生：3 分鐘玩一個</span>
<span class="audience-pill">教師：每 lab 附課堂提問</span>
<span class="audience-pill">成人：從日常 AI 疑問開始</span>
</div>
<div class="cta-row">
<a class="cta" href="#labs-section">先玩一個 lab ↓</a>
<a class="cta ghost" href="papers.html">看 AI 脈絡 →</a>
</div>
<div class="stats">
<div class="stat"><div class="num" id="totalCount">__LAB_COUNT__</div><div class="lbl">個互動 lab</div></div>
<div class="stat"><div class="num">__PAPER_COUNT__</div><div class="lbl">個 AI 脈絡節點</div></div>
<div class="stat"><div class="num">0</div><div class="lbl">帳號與 API Key</div></div>
</div>
</div>

<a class="papers-spotlight" href="papers.html">
<div>
<div class="sp-top">
<span class="sp-kicker">AI 脈絡時間軸</span>
<span class="sp-num">__PAPER_COUNT__</span>
</div>
<h2>大家最想問的 AI 關鍵問題</h2>
<p>為什麼 ChatGPT 這麼厲害？Nano Banana 改圖為什麼強？什麼時候開始談 AI 代理？先回答問題，再告訴你背後關鍵一步。</p>
</div>
<span class="go">看時間軸 →</span>
</a>
</div>
</section>

<section id="labs-section" aria-label="互動 Lab 列表">
<div class="toolbar-wrap">
<div class="toolbar-top">
<p class="showing" id="showing" aria-live="polite">顯示 43 / 43 個 lab</p>
<div class="search">
<input type="search" id="search" placeholder="搜尋 lab（標題、關鍵字或主題）" aria-label="搜尋 lab">
<button type="button" class="search-clear" id="clearSearch" aria-label="清除搜尋">×</button>
</div>
</div>
<div class="filters" id="filters" role="group" aria-label="依分類篩選 lab"></div>
</div>

<div class="grid" id="grid"></div>
</section>

<footer class="site">
<div class="footer-inner">
<div>
<strong>CAVEDU Education</strong>｜六站互連：
<span class="footer-links">
<a href="https://cavedunissin.github.io/cavedu-steam-playground/">STEAM</a>
<a href="https://cavedunissin.github.io/cavedu-physical-ai-playground/">Physical AI</a>
<a href="index.html">AI 素養</a>
<a href="https://cavedunissin.github.io/cavedu-maker-playground/">Maker</a>
<a href="https://cavedunissin.github.io/cavedu-ai-game-playground/">AI Game</a>
<a href="https://cavedunissin.github.io/cavedu-music-playground/">Music</a>
</span>
</div>
<a class="back-top" href="#top">回到頂部 ↑</a>
</div>
</footer>
</main>

<script>
"use strict";
var CATS = __CATS_JSON__;
var LABS = __LABS_JSON__;
var activeCat = "ALL";
var searchEl = document.getElementById("search");
var clearBtn = document.getElementById("clearSearch");

function catOf(code){
  for (var i = 0; i < CATS.length; i++) if (CATS[i][0] === code) return CATS[i];
  return CATS[0];
}

function renderFilters(){
  var html = '<button type="button" data-cat="ALL" aria-pressed="' + (activeCat === "ALL") + '" class="' + (activeCat === "ALL" ? "on" : "") + '">全部 <span class="cnt">' + LABS.length + '</span></button>';
  CATS.forEach(function(c){
    var n = LABS.filter(function(l){ return l.cat === c[0]; }).length;
    var isOn = activeCat === c[0];
    html += '<button type="button" data-cat="' + c[0] + '" style="--fc:' + c[3] + '" aria-pressed="' + isOn + '" class="' + (isOn ? "on" : "") + '"><span class="dot" aria-hidden="true"></span>' + c[0] + '. ' + c[1] + ' <span class="cnt">' + n + '</span></button>';
  });
  document.getElementById("filters").innerHTML = html;
  document.querySelectorAll("#filters button").forEach(function(btn){
    btn.addEventListener("click", function(){
      activeCat = btn.dataset.cat;
      renderFilters();
      render();
    });
  });
}

function filteredLabs(){
  var q = searchEl.value.trim().toLowerCase();
  return LABS.filter(function(l){
    if (activeCat !== "ALL" && l.cat !== activeCat) return false;
    if (!q) return true;
    var hay = (l.title + " " + l.blurb + " " + l.slug + " " + catOf(l.cat)[1]).toLowerCase();
    return hay.indexOf(q) >= 0;
  });
}

function resetAll(){
  activeCat = "ALL";
  searchEl.value = "";
  renderFilters();
  render();
}

function render(){
  var list = filteredLabs();
  var q = searchEl.value.trim();
  clearBtn.classList.toggle("show", q.length > 0);
  document.getElementById("showing").textContent =
    "顯示 " + list.length + " / " + LABS.length + " 個 lab" +
    (activeCat === "ALL" ? "" : "（分類：" + catOf(activeCat)[1] + "）");

  var grid = document.getElementById("grid");
  if (!list.length){
    grid.innerHTML = '<div class="empty-state"><p>找不到符合條件的互動 lab</p><button type="button" class="btn" id="resetBtn">清除篩選與搜尋</button></div>';
    document.getElementById("resetBtn").addEventListener("click", resetAll);
    return;
  }

  grid.innerHTML = list.map(function(l){
    var c = catOf(l.cat);
    return '<a class="card" style="--c:' + c[3] + ';--c-soft:' + c[4] + '" href="labs/' + l.slug + '.html">' +
      '<div class="card-head"><span class="icon-wrap">' + l.icon + '</span>' +
      '<span class="card-idx">' + l.idx + '</span>' +
      '<span class="tag">' + c[0] + '．' + c[1] + '</span></div>' +
      '<div class="card-body"><h3>' + l.title + '</h3><p>' + l.blurb + '</p>' +
      '<div class="meta"><span class="timechip">建議 ' + l.time + '</span><span class="go-lab">開始實驗 →</span></div></div></a>';
  }).join("");
}

document.getElementById("totalCount").textContent = LABS.length;
searchEl.addEventListener("input", render);
clearBtn.addEventListener("click", function(){
  searchEl.value = "";
  searchEl.focus();
  render();
});
renderFilters();
render();
</script>
""" + GOATCOUNTER_TAG + """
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
<meta property="og:type" content="website">
<meta property="og:title" content="__TITLE__｜CAVEDU AI Literacy Playground">
<meta property="og:description" content="__BLURB__">
""" + FAVICON_TAG + """
<link rel="stylesheet" href="../assets/lab.css?v=1">
</head>
<body>
__TOPBAR__
<main id="main" class="wrap">
<p class="crumb"><a href="../index.html">← 回 AI Literacy Playground 首頁</a></p>
<p class="catline"><span style="color:__CATCOLOR__;font-weight:700">__CATCODE__．__CATNAME__</span>（__CATSUB__）　<span class="timechip">建議 __TIME__</span></p>
<h1 class="lab">__TITLE__</h1>
<p class="blurb">__BLURB__</p>
<section class="panel">
<h2>動手玩</h2>
__BODY__
</section>
<div class="meta-grid">
<div class="meta-box"><h4>學習目標</h4><p>__GOAL__</p></div>
<div class="meta-box"><h4>要打破的誤解</h4><p>__MYTH__</p></div>
</div>
<details class="fold">
<summary>教師提問</summary>
<p>__TEACHER__</p>
</details>
<details class="fold promptbox">
<summary>複製這段 prompt 問 AI</summary>
<pre id="promptText">__PROMPT__</pre>
<button class="btn" id="copyPrompt" type="button">複製 prompt</button>
</details>
<p class="closing">__CLOSING__</p>
<p class="crumb"><a href="../index.html">← 回首頁看全部 lab</a>　<a href="../papers.html">AI 脈絡時間軸 →</a></p>
<footer class="site"><p>CAVEDU Education｜AI Literacy Playground：看懂 AI、查證 AI、安全地用 AI。</p></footer>
</main>
<script src="../assets/lab.js?v=6"></script>
<script>
__JS__
</script>
""" + GOATCOUNTER_TAG + """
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
        [{"idx": f"LAB {i+1:02d}", "cat": l["cat"], "slug": l["slug"], "title": l["title"],
          "blurb": l["blurb"], "time": l["time"], "icon": SLUG_ICONS[l["slug"]]} for i, l in enumerate(LABS)],
        ensure_ascii=False)
    cats_json = json.dumps(CATS, ensure_ascii=False)
    return (INDEX_TEMPLATE
            .replace("__TOPBAR__", SITES_NAV.replace("__HOME__", "index.html"))
            .replace("__LAB_COUNT__", str(len(LABS)))
            .replace("__PAPER_COUNT__", str(len(PAPERS)))
            .replace("__CATS_JSON__", cats_json)
            .replace("__LABS_JSON__", labs_json))

def render_lab(l):
    cat = CAT[l["cat"]]
    page = LAB_TEMPLATE
    repl = {
        "__TOPBAR__": SITES_NAV.replace("__HOME__", "../index.html"),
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

PAPERS_INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI 脈絡：大家最想問的問題｜CAVEDU AI Literacy Playground</title>
<meta name="description" content="為什麼 ChatGPT 這麼厲害、Nano Banana 改圖為什麼強、什麼時候開始談 AI 代理？用大眾問題串起 AI 脈絡，先回答問題，再講背後關鍵一步。">
<meta property="og:type" content="website">
<meta property="og:title" content="AI 脈絡：大家最想問的問題｜CAVEDU AI Literacy Playground">
<meta property="og:description" content="用大眾問題串起 AI 脈絡，先回答問題，再講背後關鍵一步。">
""" + FAVICON_TAG.replace("%", "%%") + """
<link rel="stylesheet" href="assets/lab.css?v=1">
</head>
<body>
%s
<main id="main" class="wrap">
<p class="crumb"><a href="index.html">← 回 AI Literacy Playground 首頁</a></p>
<section class="hero">
<p class="kicker">AI TIMELINE</p>
<h1>AI 脈絡：先回答<br>大家最想問的問題</h1>
<p>每個節點先是一個大家會問的問題，再講背後關鍵一步；出處放在頁尾小字。</p>
<div class="stats">
<div class="stat"><div class="num">%d</div><div class="lbl">個脈絡節點（與 36 個 lab 分開計算）</div></div>
<div class="stat"><div class="num">%d</div><div class="lbl">個時代</div></div>
<div class="stat"><div class="num">2</div><div class="lbl">篇批判線，提醒你算帳</div></div>
</div>
</section>
<h2 class="top-q-title">先隨機看三個問題<button class="shuffle-btn" id="shuffleQ" type="button">換一組</button></h2>
<div class="paper-grid top-grid" id="topGrid">%s</div>
%s
%s
<script>
var ALLQ=%s;
function drawQ(){var pool=ALLQ.slice();for(var i=pool.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=pool[i];pool[i]=pool[j];pool[j]=t;}
document.getElementById('topGrid').innerHTML=pool.slice(0,3).map(function(q){
return '<a class="paper-card top-q" style="--ec:#b45309" href="papers/'+q.slug+'.html"><span class="yr">?</span><h3>'+q.nick+'</h3><p>'+q.one+'</p></a>';}).join('');}
document.getElementById('shuffleQ').addEventListener('click',drawQ);drawQ();
</script>
<footer class="site"><p>CAVEDU Education｜問題先行、論文是路標；原文與官方來源在每篇頁尾。批判線兩篇（人臉辨識公平、隨機鸚鵡）和技術線一樣重要。</p></footer>
</main>
""" + GOATCOUNTER_TAG + """
</body>
</html>
"""

PAPER_TEMPLATE = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s（%d）｜AI 脈絡｜CAVEDU AI Literacy Playground</title>
<meta name="description" content="%s">
<meta property="og:type" content="article">
""" + FAVICON_TAG.replace("%", "%%") + """
<link rel="stylesheet" href="../assets/lab.css?v=1">
</head>
<body>
%s
<main id="main" class="wrap">
<p class="crumb"><a href="../papers.html">← 回 AI 脈絡時間軸</a>　<a href="../index.html">回首頁</a></p>
<section class="paper-hero" style="background:%s">
<div class="yr">%d</div>
<h1>%s</h1>
<p class="en">路標：%s｜%s %s</p>
%s
<div class="art">%s</div>
</section>
%s
<section class="block"><h2>那時候卡在哪</h2><p>%s</p></section>
<section class="block"><h2>關鍵一步</h2><p><strong>%s</strong></p>
<p class="metaphor">生活比喻：%s</p></section>
<section class="block"><h2>世界變了什麼</h2><p>%s</p></section>
<section class="block"><h2>動手玩</h2><p>不用先讀論文，先玩這兩個 lab，感覺會先到：</p>
<div class="lab-links">%s</div></section>
<p class="src">路標出處：%s（%d），%s。難度：%s。原文／官方來源：<a href="%s">%s</a><br>
本頁為白話導讀，圖為自製示意，未使用論文圖文；細節與數字請以原文為準。</p>
<p class="crumb"><a href="../papers.html">← 回時間軸看全部節點</a></p>
<footer class="site"><p>CAVEDU Education｜AI Literacy Playground：看懂 AI、查證 AI、安全地用 AI。</p></footer>
</main>
""" + GOATCOUNTER_TAG + """
</body>
</html>
"""

def paper_svg(icon):
 shapes = {
  "trees": '<path d="M60 90 V55 M60 70 L35 45 M60 62 L88 38" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="35" cy="40" r="13" fill="#fbbf24"/><circle cx="90" cy="33" r="13" fill="#fff"/><circle cx="60" cy="48" r="11" fill="#fbbf24"/><path d="M170 90 V55 M170 70 L145 45 M170 62 L198 38" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="145" cy="40" r="13" fill="#fff"/><circle cx="200" cy="33" r="13" fill="#fbbf24"/><circle cx="170" cy="48" r="11" fill="#fff"/><path d="M280 90 V55 M280 70 L255 45 M280 62 L308 38" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="255" cy="40" r="13" fill="#fbbf24"/><circle cx="310" cy="33" r="13" fill="#fff"/><circle cx="280" cy="48" r="11" fill="#fbbf24"/>',
  "dots": '<circle cx="80" cy="35" r="12" fill="#fbbf24"/><circle cx="115" cy="55" r="12" fill="#fff"/><circle cx="90" cy="78" r="12" fill="#fff"/><circle cx="230" cy="30" r="12" fill="#fff"/><circle cx="265" cy="52" r="12" fill="#fbbf24"/><circle cx="240" cy="78" r="12" fill="#fff"/><path d="M140 55 H200" stroke="#fff" stroke-width="4" stroke-dasharray="8 7"/>',
  "funnel": '<rect x="40" y="25" width="70" height="60" rx="8" fill="#fff"/><rect x="150" y="40" width="40" height="30" rx="8" fill="#fbbf24"/><rect x="230" y="25" width="70" height="60" rx="8" fill="#fff"/><path d="M115 55 H145 M195 55 H225" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
  "grid": ''.join('<rect x="%d" y="%d" width="42" height="42" rx="7" fill="%s"/>' % (40+(i%6)*52, 18+(i//6)*52, '#fbbf24' if i%3==0 else '#fff') for i in range(12)),
  "layers": '<rect x="50" y="20" width="240" height="16" rx="8" fill="#fff"/><rect x="80" y="46" width="180" height="16" rx="8" fill="#fbbf24"/><rect x="110" y="72" width="120" height="16" rx="8" fill="#fff"/>',
  "arrow": '<circle cx="70" cy="70" r="14" fill="#fff"/><circle cx="270" cy="30" r="14" fill="#fbbf24"/><path d="M88 62 L248 36" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M232 28 L252 34 L238 50" stroke="#fbbf24" stroke-width="5" fill="none" stroke-linecap="round"/>',
  "versus": '<circle cx="95" cy="55" r="34" fill="#fff"/><circle cx="245" cy="55" r="34" fill="#fbbf24"/><path d="M140 55 H200 M185 40 L202 55 L185 70" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>',
  "focus": '<circle cx="170" cy="55" r="16" fill="#fbbf24"/><circle cx="60" cy="25" r="9" fill="#fff"/><circle cx="60" cy="85" r="9" fill="#fff"/><circle cx="285" cy="25" r="9" fill="#fff"/><circle cx="285" cy="85" r="9" fill="#fff"/><path d="M70 30 L152 48 M70 80 L152 62 M275 30 L188 48 M275 80 L188 62" stroke="#fff" stroke-width="3" opacity=".75"/>',
  "shortcut": '<rect x="45" y="35" width="55" height="42" rx="8" fill="#fff"/><rect x="145" y="35" width="55" height="42" rx="8" fill="#fff" opacity=".55"/><rect x="245" y="35" width="55" height="42" rx="8" fill="#fbbf24"/><path d="M60 100 Q172 128 285 100" stroke="#fbbf24" stroke-width="5" fill="none" stroke-linecap="round"/>',
  "board": ''.join('<rect x="%d" y="%d" width="34" height="34" rx="5" fill="%s"/>' % (95+(i%5)*36, 8+(i//5)*36, '#fbbf24' if i in (6,12) else ('#fff' if (i//5+i)%2 else '#ffffff55')) for i in range(15)) + '<circle cx="189" cy="62" r="11" fill="#2e1065"/>',
  "book": '<path d="M170 25 Q130 8 80 20 V90 Q130 78 170 95 Q210 78 260 90 V20 Q210 8 170 25Z" fill="#fff"/><path d="M170 25 V95" stroke="#fbbf24" stroke-width="5"/>',
  "faces": '<circle cx="85" cy="42" r="24" fill="#fde68a"/><circle cx="170" cy="42" r="24" fill="#d97706"/><circle cx="255" cy="42" r="24" fill="#92400e"/><rect x="55" y="80" width="60" height="12" rx="6" fill="#fff"/><rect x="140" y="80" width="60" height="12" rx="6" fill="#fbbf24"/><rect x="225" y="80" width="60" height="12" rx="6" fill="#be185d"/>',
  "curve": '<path d="M40 15 Q120 85 300 95" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="75" cy="48" r="9" fill="#fbbf24"/><circle cx="150" cy="78" r="9" fill="#fbbf24"/><circle cx="240" cy="90" r="9" fill="#fbbf24"/><path d="M40 105 H305 M40 105 V10" stroke="#fff" stroke-width="3" opacity=".6"/>',
  "chat": '<rect x="45" y="18" width="170" height="52" rx="14" fill="#fff"/><path d="M80 70 L72 95 L115 70Z" fill="#fff"/><circle cx="85" cy="44" r="8" fill="#6d28d9"/><circle cx="125" cy="44" r="8" fill="#f59e0b"/><circle cx="165" cy="44" r="8" fill="#6d28d9"/><rect x="235" y="35" width="75" height="40" rx="12" fill="#fbbf24"/>',
  "noise": ''.join('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity=".9"/>' % (35+(i*37)%270, 18+(i*23)%78, 3+(i%4), '#fbbf24' if i%4==0 else '#fff') for i in range(46)) + '<circle cx="255" cy="55" r="30" fill="none" stroke="#fbbf24" stroke-width="6"/>',
  "align": '<rect x="45" y="22" width="80" height="66" rx="10" fill="#fff"/><circle cx="85" cy="48" r="14" fill="#f59e0b"/><path d="M55 82 L78 62 L95 74 L108 64 L118 82Z" fill="#6d28d9"/><rect x="215" y="30" width="95" height="14" rx="7" fill="#fff"/><rect x="215" y="55" width="70" height="14" rx="7" fill="#fbbf24"/><path d="M135 55 H205" stroke="#fff" stroke-width="5" stroke-dasharray="8 7"/>',
  "fold": '<path d="M60 85 Q110 10 165 55 Q220 100 280 25" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="60" cy="85" r="13" fill="#fbbf24"/><circle cx="165" cy="55" r="13" fill="#fbbf24"/><circle cx="280" cy="25" r="13" fill="#fff"/>',
  "parrot": '<ellipse cx="160" cy="58" rx="42" ry="36" fill="#fbbf24"/><circle cx="198" cy="34" r="22" fill="#fff"/><path d="M216 30 Q245 38 218 54Z" fill="#be185d"/><circle cx="202" cy="30" r="5" fill="#2e1065"/><path d="M125 85 Q95 105 70 100 Q100 78 118 66Z" fill="#fff"/><rect x="240" y="20" width="70" height="34" rx="12" fill="#fff"/><circle cx="258" cy="37" r="5" fill="#6d28d9"/><circle cx="275" cy="37" r="5" fill="#f59e0b"/><circle cx="292" cy="37" r="5" fill="#6d28d9"/>',
  "thumbs": '<rect x="70" y="25" width="85" height="60" rx="12" fill="#fff"/><path d="M92 68 L105 42 Q112 30 120 40 L116 52 H136 V72 H98Z" fill="#6d28d9"/><rect x="195" y="25" width="85" height="60" rx="12" fill="#ffffff66"/><path d="M217 42 L230 68 Q237 80 245 70 L241 58 H261 V38 H223Z" fill="#fff"/>',
  "open": '<rect x="95" y="30" width="110" height="70" rx="10" fill="#fff"/><path d="M205 42 L275 22 V82 L205 100Z" fill="#fbbf24"/><circle cx="150" cy="65" r="16" fill="#6d28d9"/>',
  "eye": '<rect x="55" y="18" width="165" height="80" rx="12" fill="#fff"/><circle cx="100" cy="45" r="13" fill="#f59e0b"/><path d="M65 92 L118 58 L152 80 L178 62 L212 92Z" fill="#c4b5fd"/><path d="M238 78 L292 24 L308 40 L254 94 L232 100Z" fill="#fbbf24" stroke="#2e1065" stroke-width="3" stroke-linejoin="round"/><path d="M292 24 L308 40 L298 50 L282 34Z" fill="#2e1065"/><path d="M258 12 l3 9 9 3 -9 3 -3 9 -3 -9 -9 -3 9 -3Z" fill="#fff"/>',
  "spark": '<path d="M170 8 l10 34 34 10 -34 10 -10 34 -10 -34 -34 -10 34 -10Z" fill="#fbbf24"/><circle cx="90" cy="80" r="9" fill="#fff"/><circle cx="258" cy="82" r="7" fill="#fff"/><circle cx="262" cy="30" r="6" fill="#fff" opacity=".7"/>',
  "maze": '<path d="M60 95 V25 H280 V95 M60 60 H210 M130 95 V60" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="60" cy="95" r="10" fill="#fbbf24"/><path d="M255 42 l16 12 -16 12Z" fill="#fbbf24"/>',
  "snow": '<g stroke="#fff" stroke-width="6" stroke-linecap="round"><path d="M170 15 V100 M97 37 L243 78 M243 37 L97 78"/></g><circle cx="170" cy="57" r="11" fill="#fbbf24"/><circle cx="80" cy="95" r="6" fill="#fff" opacity=".8"/><circle cx="265" cy="95" r="6" fill="#fff" opacity=".8"/>',
  "school": ''.join('<rect x="%d" y="30" width="46" height="58" rx="9" fill="%s"/>' % (52+i*62, '#fbbf24' if i==2 else '#fff') for i in range(4)) + '<path d="M75 52 h0 M137 52 h0 M199 52 h0 M261 52 h0" stroke="#6d28d9" stroke-width="10" stroke-linecap="round"/>',
  "boxes": '<rect x="45" y="22" width="120" height="72" rx="8" fill="none" stroke="#fbbf24" stroke-width="6"/><rect x="185" y="38" width="105" height="58" rx="8" fill="none" stroke="#fff" stroke-width="6"/><circle cx="105" cy="58" r="17" fill="#fff"/><path d="M215 82 Q240 52 262 82Z" fill="#fbbf24"/>',
  "stamp": '<rect x="70" y="20" width="150" height="75" rx="10" fill="#fff"/><circle cx="145" cy="57" r="24" fill="none" stroke="#6d28d9" stroke-width="5" stroke-dasharray="7 6"/><path d="M133 57 l9 9 17 -18" stroke="#f59e0b" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M245 88 L292 30 L306 42 L262 98Z" fill="#fbbf24"/>',
  "pen": '<path d="M120 95 L215 18 L238 38 L150 105 L112 112Z" fill="#fbbf24" stroke="#2e1065" stroke-width="3" stroke-linejoin="round"/><path d="M215 18 L238 38 L226 50 L203 30Z" fill="#2e1065"/><path d="M60 102 Q110 82 160 100 T290 96" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="2 10"/>',
  "cursor": '<rect x="55" y="15" width="230" height="78" rx="10" fill="#fff"/><rect x="55" y="15" width="230" height="18" rx="9" fill="#ddd6fe"/><circle cx="72" cy="24" r="5" fill="#be185d"/><circle cx="90" cy="24" r="5" fill="#f59e0b"/><rect x="75" y="48" width="120" height="12" rx="6" fill="#c4b5fd"/><rect x="75" y="68" width="80" height="12" rx="6" fill="#e9e2fb"/><path d="M215 58 L215 98 L228 86 L236 102 L246 97 L238 82 L254 82Z" fill="#fbbf24" stroke="#2e1065" stroke-width="3"/>',
 }
 return '<svg viewBox="0 0 340 115" role="img" aria-label="示意圖">' + shapes.get(icon, shapes["dots"]) + '</svg>'


# ============ 節點頁互動參數（概念呈現，不求嚴謹；Tseng 2026-12-18） ============
def _ix(title, hint, controls, js):
    return ('<section class="block interactive"><h2>動手玩參數：%s</h2>'
            '<p class="hint">%s（概念示範，數字是教學模型，不是論文數據。）</p>%s'
            '<div class="metrics" id="ixm"></div></section><script>%s</script>') % (title, hint, controls, js)

def _slider(id_, label, mn, mx, val, unit=""):
    return ('<div class="controls"><label class="ctrl"><span>%s <b id="%sVal"></b></span>'
            '<input type="range" id="%s" min="%s" max="%s" step="1" value="%s"></label></div>'
            '<canvas class="viz" id="ixc" width="680" height="260"></canvas>') % (label, id_, id_, mn, mx, val)

_IX_JS_HEAD = """
function ixEl(id){return document.getElementById(id);}
function ixV(id){return parseFloat(ixEl(id).value);}
function ixMetric(k,v,sub){return '<div class="metric"><div class="k">'+k+'</div><div class="v">'+v+'</div><div class="s">'+sub+'</div></div>';}
function ixBind(id,fn){var e=ixEl(id);function u(){ixEl(id+'Val').textContent=e.value;fn();}e.addEventListener('input',u);u();}
function ixRng(seed){var a=seed>>>0;return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
"""

INTERACTIVES = {
"random-forests": _ix("樹種越多，投票越穩嗎？",
  "同一批資料（紫點／橘點兩類），拉動樹的數量，看新資料點的投票結果與穩定度怎麼變。",
  _slider("trees", "決策樹數量", 1, 101, 5),
  _IX_JS_HEAD + """
var pts=[],r=ixRng(42);
for(var i=0;i<90;i++){var c=i%2;pts.push({x:c?0.62+ (r()-0.5)*0.55:0.38+(r()-0.5)*0.55,y:c?0.40+(r()-0.5)*0.6:0.60+(r()-0.5)*0.6,c:c});}
function draw(){var n=Math.round(ixV('trees'));if(n%2===0)n+=1;
var cv=ixEl('ixc'),g=cv.getContext('2d');g.clearRect(0,0,680,260);
var rr=ixRng(7),votes=0;
for(var t=0;t<n;t++){var th=0.5+(rr()-0.5)*0.35,sl=(rr()-0.5)*0.9;
 g.strokeStyle='rgba(109,40,217,0.16)';g.beginPath();
 g.moveTo(40,240-(th-sl*0.5)*220);g.lineTo(640,240-(th+sl*0.5)*220);g.stroke();
 if(0.55>th+sl*0.05)votes++;}
pts.forEach(function(p){g.fillStyle=p.c?'#f59e0b':'#6d28d9';g.beginPath();g.arc(40+p.x*600,240-p.y*220,5,0,7);g.fill();});
g.fillStyle='#be185d';g.beginPath();g.arc(40+0.55*600,240-0.55*220,10,0,7);g.fill();
g.fillStyle='#fff';g.font='bold 13px sans-serif';g.fillText('?',40+0.55*600-4,240-0.55*220+5);
var share=Math.round(votes/n*100),stable=Math.min(99,Math.round(62+38*(1-Math.exp(-n/18))));
ixEl('ixm').innerHTML=ixMetric('樹的數量',n+' 棵','每棵看不同資料、問不同問題')
+ixMetric('紅點投票','紫隊 '+share+'%','多數決決定紅點是哪一類')
+ixMetric('換批資料還穩嗎',stable+'%','樹越多，結果越不翻盤（概念值）');}
ixBind('trees',draw);
"""),
"how-ai-learns": _ix("五種學法，點一點看差別",
  "點每個學法，看它需要什麼資料、典型例子與代價。",
  '<div class="type-btns" id="typeBtns"></div><div class="out" id="typeOut"></div>',
  _IX_JS_HEAD + """
var TYPES=[
['監督式學習','題目＋標準答案','垃圾郵件分類、人臉辨識','標註最貴，答案品質決定上限'],
['非監督學習','只有資料，沒答案','顧客分群、異常偵測','便宜，但分出來的群要人來解讀'],
['半監督學習','少量答案＋大量無標資料','少量標註的醫療影像','省標註成本，方法較複雜'],
['強化學習','動作＋獎懲回饋','AlphaGo、機器人控制','要能試錯的環境，真實世界試錯很貴'],
['模仿學習','專家示範','機器人學抓取、自駕車起步','學得快，但示範沒遇過的情況就傻眼']];
var box=ixEl('typeBtns');
TYPES.forEach(function(t,i){var b=document.createElement('button');b.textContent=t[0];
b.onclick=function(){box.querySelectorAll('button').forEach(function(x){x.classList.remove('on');});b.classList.add('on');
ixEl('typeOut').innerHTML='<strong>'+t[0]+'</strong>｜需要：'+t[1]+'<br>例子：'+t[2]+'<br>代價：'+t[3];};
box.appendChild(b);if(i===0)b.click();});
"""),
"perception-ai": _ix("信心門檻拉多高，才不會亂框？",
  "畫面裡有 6 個候選物件，各有信心分數。拉門檻，看框留下幾個、漏掉幾個。",
  _slider("thr", "信心門檻 %", 10, 95, 50),
  _IX_JS_HEAD + """
var OBJS=[['貓',92,60,50,150,110],['狗',78,280,90,170,100],['椅子',64,480,120,120,90],['影子?',41,150,160,110,60],['窗簾?',33,420,30,140,70],['真貓(小)',57,540,180,80,55]];
function draw(){var th=ixV('thr'),cv=ixEl('ixc'),g=cv.getContext('2d');
g.fillStyle='#f5f0ff';g.fillRect(0,0,680,260);
var kept=0,missed=0;
OBJS.forEach(function(o){var real=o[0].indexOf('?')<0;
 if(o[1]>=th){kept++;g.strokeStyle=real?'#6d28d9':'#be185d';g.lineWidth=3;g.strokeRect(o[2],o[3],o[4],o[5]);
  g.fillStyle=g.strokeStyle;g.font='bold 15px sans-serif';g.fillText(o[0]+' '+o[1]+'%',o[2]+4,o[3]-6);}
 else{if(real)missed++;g.strokeStyle='#d6cdea';g.lineWidth=2;g.setLineDash([5,5]);g.strokeRect(o[2],o[3],o[4],o[5]);g.setLineDash([]);}});
ixEl('ixm').innerHTML=ixMetric('留下的框',kept+' 個','門檻 '+th+'%')
+ixMetric('漏掉的真物件',missed+' 個','門檻太高會漏')
+ixMetric('取捨','精確率 vs 召回率','沒有免費的門檻');}
ixBind('thr',draw);
"""),
"gan": _ix("造假者與鑑定師，練幾輪才像？",
  "拉訓練輪數，看假圖品質與鑑定師抓假率怎麼此消彼長。",
  _slider("rounds", "對練輪數（千輪）", 0, 100, 10),
  _IX_JS_HEAD + """
function draw(){var n=ixV('rounds'),cv=ixEl('ixc'),g=cv.getContext('2d');
g.clearRect(0,0,680,260);g.strokeStyle='#e3d9ef';g.strokeRect(50,20,580,200);
function curve(f,color){g.strokeStyle=color;g.lineWidth=3;g.beginPath();
 for(var x=0;x<=100;x+=2){var px=50+x*5.8,py=220-f(x)*200;x===0?g.moveTo(px,py):g.lineTo(px,py);}g.stroke();}
curve(function(x){return 1-Math.exp(-x/28);},'#6d28d9');
curve(function(x){return 0.5+0.45*Math.exp(-x/35)*Math.cos(x/9);},'#f59e0b');
var mx=50+n*5.8;g.strokeStyle='#be185d';g.beginPath();g.moveTo(mx,20);g.lineTo(mx,220);g.stroke();
g.font='bold 14px sans-serif';g.fillStyle='#6d28d9';g.fillText('造假品質',70,42);
g.fillStyle='#b45309';g.fillText('鑑定師抓假率',70,64);
var q=Math.round((1-Math.exp(-n/28))*100);
ixEl('ixm').innerHTML=ixMetric('對練',n+' 千輪','兩邊一起進步')
+ixMetric('假圖品質',q+'%','越練越真（概念值）')
+ixMetric('提醒','造假成本下降','查證要跟上');}
ixBind('rounds',draw);
"""),
"ddpm": _ix("去噪幾步，圖才洗得出來？",
  "拉去噪步數，看一團噪點怎麼逐步變成一張圖。",
  _slider("steps", "去噪步數", 0, 50, 5),
  _IX_JS_HEAD + """
function draw(){var n=ixV('steps'),cv=ixEl('ixc'),g=cv.getContext('2d');
g.fillStyle='#2e1065';g.fillRect(0,0,680,260);
var r=ixRng(99),clean=Math.min(1,n/42);
for(var i=0;i<420;i++){var a=r()*6.283,rad=78*Math.sqrt(r());
 var tx=340+Math.cos(a)*rad,ty=130+Math.sin(a)*rad*0.82;
 var nx=40+r()*600,ny=15+r()*230;
 var x=nx+(tx-nx)*clean,y=ny+(ty-ny)*clean;
 g.fillStyle=i%5?'#ede9fe':'#fbbf24';g.globalAlpha=0.35+0.65*clean;
 g.beginPath();g.arc(x,y,2.6,0,7);g.fill();}
g.globalAlpha=1;
ixEl('ixm').innerHTML=ixMetric('去噪步數',n+' 步','每步去掉一點噪')
+ixMetric('成形程度',Math.round(clean*100)+'%','概念示範')
+ixMetric('取捨','步數多=慢但穩','加速生成是熱門研究');}
ixBind('steps',draw);
"""),
"scaling-laws": _ix("模型放大十倍，好多少？",
  "拉模型規模，看誤差怎麼沿著規律下降——以及邊際效益遞減。",
  _slider("scale", "模型規模（log10 參數）", 8, 12, 9),
  _IX_JS_HEAD + """
function draw(){var s=ixV('scale'),cv=ixEl('ixc'),g=cv.getContext('2d');
g.clearRect(0,0,680,260);g.strokeStyle='#e3d9ef';g.strokeRect(60,20,560,200);
g.strokeStyle='#6d28d9';g.lineWidth=3;g.beginPath();
for(var x=8;x<=12.01;x+=0.1){var err=Math.pow(10,-(x-8)*0.32);
 var px=60+(x-8)*140,py=40+err*170;x===8?g.moveTo(px,py):g.lineTo(px,py);}g.stroke();
var e=Math.pow(10,-(s-8)*0.32),mx=60+(s-8)*140,my=40+e*170;
g.fillStyle='#be185d';g.beginPath();g.arc(mx,my,9,0,7);g.fill();
g.font='bold 14px sans-serif';g.fillStyle='#6b5b7a';g.fillText('誤差 →',70,42);g.fillText('模型規模 →',520,245);
ixEl('ixm').innerHTML=ixMetric('參數規模','10^'+s,'約 '+(Math.pow(10,s)/1e9).toFixed(s<9?2:0)+' 十億')
+ixMetric('相對誤差',Math.round(e*100)+'%','以 10^8 為 100%（概念值）')
+ixMetric('重點','可預測，但越來越貴','資料也要跟著變多');}
ixBind('scale',draw);
"""),
"ai-watermark": _ix("浮水印埋多深，才驗得出來？",
  "拉訊號強度，看偵測分數與畫質代價。強到看得見就沒意義了。",
  _slider("wm", "浮水印訊號強度", 0, 100, 30),
  _IX_JS_HEAD + """
function draw(){var w=ixV('wm'),cv=ixEl('ixc'),g=cv.getContext('2d');
var r=ixRng(5);
for(var y=0;y<13;y++)for(var x=0;x<34;x++){
 var base=200+Math.round(40*Math.sin(x/5+y/3));
 var sig=((x*7+y*13)%5===0)?w*0.9:0;
 g.fillStyle='rgb('+(base-60)+','+(base-90)+','+Math.min(255,base+sig)+')';
 g.fillRect(20+x*19,15+y*18,17,16);}
var det=Math.round(100/(1+Math.exp(-(w-26)/7)));
ixEl('ixm').innerHTML=ixMetric('訊號強度',w,'太弱驗不出、太強看得見')
+ixMetric('偵測信心',det+'%','概念值')
+ixMetric('限制','沒埋就驗不出','證明來源，不證明真假');}
ixBind('wm',draw);
"""),
"sota-astra-pen": _ix("筆桿傾斜多少，猜得出筆畫方向？",
  "拉筆桿傾斜角度，看反推的筆尖軌跡方向。這是概念示範，不是真的判字。",
  _slider("tilt", "筆桿傾斜角度（度）", -60, 60, 20),
  _IX_JS_HEAD + """
function draw(){var t=ixV('tilt')*Math.PI/180,cv=ixEl('ixc'),g=cv.getContext('2d');
g.clearRect(0,0,680,260);
g.fillStyle='#f5f0ff';g.fillRect(0,190,680,70);
g.fillStyle='#6b5b7a';g.font='14px sans-serif';g.fillText('紙面（被遮住，看不到）',24,215);
var tipx=340,tipy=195,topx=tipx+Math.sin(t)*170,topy=tipy-Math.cos(t)*170;
g.strokeStyle='#f59e0b';g.lineWidth=13;g.lineCap='round';
g.beginPath();g.moveTo(tipx,tipy);g.lineTo(topx,topy);g.stroke();
g.strokeStyle='#2e1065';g.lineWidth=4;g.beginPath();g.moveTo(tipx,tipy);g.lineTo(tipx+Math.sin(t)*26,tipy-Math.cos(t)*26);g.stroke();
g.strokeStyle='#be185d';g.setLineDash([6,6]);g.lineWidth=3;
g.beginPath();g.moveTo(tipx,tipy);g.lineTo(tipx-Math.sin(t)*120,tipy+34);g.stroke();g.setLineDash([]);
var dir=ixV('tilt')>12?'往右下運筆':(ixV('tilt')<-12?'往左下運筆':'接近垂直落筆');
ixEl('ixm').innerHTML=ixMetric('傾斜角度',ixV('tilt')+'°','筆桿看得到、筆尖看不到')
+ixMetric('反推方向',dir,'角度變化→軌跡（概念）')
+ixMetric('證據等級','社群示範','非官方 benchmark');}
ixBind('tilt',draw);
"""),
"alphazero": _ix("自我對弈多少盤，棋力漲多快？",
  "拉自我對弈盤數（log），看棋力曲線怎麼衝上去又趨緩。",
  _slider("games", "自我對弈盤數（log10）", 2, 8, 4),
  _IX_JS_HEAD + """
function draw(){var s=ixV('games'),cv=ixEl('ixc'),g=cv.getContext('2d');
g.clearRect(0,0,680,260);g.strokeStyle='#e3d9ef';g.strokeRect(60,20,560,200);
g.strokeStyle='#6d28d9';g.lineWidth=3;g.beginPath();
for(var x=2;x<=8.01;x+=0.1){var elo=1/(1+Math.exp(-(x-4.6)*1.5));
 var px=60+(x-2)*93,py=220-elo*190;x===2?g.moveTo(px,py):g.lineTo(px,py);}g.stroke();
var e=1/(1+Math.exp(-(s-4.6)*1.5)),mx=60+(s-2)*93,my=220-e*190;
g.fillStyle='#be185d';g.beginPath();g.arc(mx,my,9,0,7);g.fill();
g.font='bold 14px sans-serif';g.fillStyle='#6b5b7a';g.fillText('棋力 →',70,42);
ixEl('ixm').innerHTML=ixMetric('自我對弈','10^'+s+' 盤','零人類棋譜')
+ixMetric('相對棋力',Math.round(e*100)+'%','概念曲線')
+ixMetric('邊界','規則清楚才成立','真實世界獎勵沒這麼乾淨');}
ixBind('games',draw);
"""),
}

TOP_QUESTIONS = ["why-chatgpt", "why-nano-banana", "when-ai-agents"]

STAGES_HTML = """
<section class="stages"><h2>一條曲線看懂 AI 演進：感知 → 生成 → 代理 → 實體</h2>
<p class="sub">黃仁勳常講的四階段（本站用自己的圖與話重畫）：每一階段，AI 多接手一件事。</p>
<svg viewBox="0 0 720 150" role="img" aria-label="AI 四階段演進曲線" style="width:100%;height:auto">
<defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#6d28d9"/><stop offset=".55" stop-color="#c026d3"/><stop offset="1" stop-color="#be185d"/></linearGradient></defs>
<path d="M30 128 C220 122 330 108 470 66 C560 40 640 24 695 16" fill="none" stroke="url(#sg)" stroke-width="7" stroke-linecap="round"/>
<circle cx="105" cy="124" r="13" fill="#6d28d9"/><circle cx="300" cy="112" r="13" fill="#9333ea"/>
<circle cx="490" cy="60" r="13" fill="#c026d3"/><circle cx="655" cy="22" r="15" fill="#be185d"/>
<text x="105" y="102" text-anchor="middle" font-size="17" font-weight="700" fill="#4c1d95">Perception</text>
<text x="300" y="90" text-anchor="middle" font-size="17" font-weight="700" fill="#7e22ce">Generative</text>
<text x="490" y="38" text-anchor="middle" font-size="17" font-weight="700" fill="#a21caf">Agentic</text>
<text x="640" y="58" text-anchor="middle" font-size="17" font-weight="700" fill="#9d174d">Physical</text>
</svg>
<div class="stage-grid">
<div class="stage" style="background:#6d28d9"><div class="yr">2012 AlexNet 之後</div><h3>Perception AI 感知</h3><p>AI 學會看與聽：語音辨識、推薦、醫療影像。回答「這是什麼」。</p></div>
<div class="stage" style="background:#9333ea"><div class="yr">2022 ChatGPT 之後</div><h3>Generative AI 生成</h3><p>AI 學會產出：寫文案、畫圖、寫程式。回答「幫我做一個」。</p></div>
<div class="stage" style="background:#c026d3"><div class="yr">2023 代理熱之後</div><h3>Agentic AI 代理</h3><p>AI 學會做事：coding assistant、客服、病患照護。回答「幫我辦完」。</p></div>
<div class="stage" style="background:#be185d"><div class="yr">現在進行式</div><h3>Physical AI 實體</h3><p>AI 走進真實世界：自駕車、通用機器人。這正是 CAVEDU 的本行——<a href="https://cavedunissin.github.io/cavedu-physical-ai-playground/" style="color:#fde68a;font-weight:700">去 Physical AI Playground 玩 →</a></p></div>
</div></section>
"""

def render_papers_index():
 by_slug = {pp["slug"]: pp for pp in PAPERS}
 top = []
 for slug in TOP_QUESTIONS:
  pp = by_slug[slug]
  top.append('<a class="paper-card top-q" style="--ec:#b45309" href="papers/%s.html"><span class="yr">?</span><h3>%s</h3><p>%s</p></a>' % (slug, html.escape(pp["nick"]), html.escape(pp["one"])))
 era_html = []
 for idx in range(len(ERAS)-1, -1, -1):
  name, years, color, question, story = ERAS[idx]
  cards = []
  for pp in sorted([x for x in PAPERS if x["era"] == idx], key=lambda x: -x["year"]):
   crit = '<span class="crit">批判線：提醒</span>' if "批判線" in pp["nick"] else ""
   cards.append('<a class="paper-card" style="--ec:%s" href="papers/%s.html"><span class="yr">%d</span><h3>%s</h3><p class="en">%s</p><p>%s</p>%s</a>' % (color, pp["slug"], pp["year"], html.escape(pp["nick"]), html.escape(pp["en"]), html.escape(pp["one"]), crit))
  era_html.append('<section class="era"><div class="era-band" style="--ec:%s"><div class="years">%s</div><h2>%s</h2><p class="q">%s</p><p>%s</p></div><div class="paper-grid">%s</div></section>' % (color, years, name, html.escape(question), html.escape(story), "".join(cards)))
 allq = json.dumps([{"slug": pp["slug"], "nick": pp["nick"], "one": pp["one"]} for pp in PAPERS], ensure_ascii=False)
 return PAPERS_INDEX_TEMPLATE % (SITES_NAV.replace("__HOME__", "index.html"), len(PAPERS), len(ERAS), "".join(top), STAGES_HTML, "".join(era_html), allq)

def render_paper(pp):
 name, years, color, _q, _st = ERAS[pp["era"]]
 lab_by_slug = {l["slug"]: l for l in LABS}
 lab_links = "".join('<a href="../labs/%s.html">%s →</a>' % (slug, html.escape(lab_by_slug[slug]["title"])) for slug in pp["labs"])
 crit = '<p><span class="crit">批判線：這篇是提醒，不是新模型</span></p>' if "批判線" in pp["nick"] else ""
 title = pp["nick"].replace("", "")
 return PAPER_TEMPLATE % (html.escape(title), pp["year"], html.escape(pp["one"]), SITES_NAV.replace("__HOME__", "../index.html"), color, pp["year"], html.escape(title), html.escape(pp["en"]), name, years, crit, paper_svg(pp["icon"]), INTERACTIVES.get(pp["slug"], ""), html.escape(pp["stuck"]), html.escape(pp["insight"]), html.escape(pp["metaphor"]), html.escape(pp["world"]), lab_links, html.escape(pp["authors"]), pp["year"], html.escape(pp["venue"]), pp["level"], pp["url"], pp["url"])

def render_readme():
    lines = [
        "# CAVEDU AI Literacy Playground",
        "",
        "看懂 AI、查證 AI、安全地用 AI。對象：國中以上學生、教師、一般成人。",
        "",
        "本站回答的問題：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用？",
        "不訓練真模型、不需帳號、不需 API Key、無外部 CDN，純 HTML/CSS/JS，離線可跑。",
        "",
        "六站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)、"
        "[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)、"
        "[AI 素養](https://cavedunissin.github.io/cavedu-ai-literacy-playground/)、"
        "[Maker](https://cavedunissin.github.io/cavedu-maker-playground/)、"
        "[AI Game](https://cavedunissin.github.io/cavedu-ai-game-playground/)、"
        "[Music](https://cavedunissin.github.io/cavedu-music-playground/)。",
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
        "首頁數字由產生器依清單填入 HTML。",
        "",
        "## Lab 清單（%d 個）" % len(LABS),
        "",
    ]
    for code, name, sub, _color, _soft in CATS:
        group = [l for l in LABS if l["cat"] == code]
        lines.append("### %s. %s（%s，%d 個）" % (code, name, sub, len(group)))
        lines.append("")
        lines.append("| Lab | slug | 建議時間 |")
        lines.append("|---|---|---|")
        for l in group:
            lines.append("| %s | `labs/%s.html` | %s |" % (l["title"], l["slug"], l["time"]))
        lines.append("")
    lines += [
        "## AI 脈絡時間軸（%d 個節點，與 lab 分開計算）" % len(PAPERS),
        "",
        "入口：`papers.html`（頂部隨機三個問題＋四階段曲線＋六時代時間軸，最新在最上面）；每節點一頁在 `papers/<slug>.html`，問題式標題，論文只是路標。",
        "四塊：那時候卡在哪／關鍵一步（含生活比喻）／世界變了什麼／動手玩（連既有 lab）。",
        "定位是大眾科普問題驅動，不是學術站：先回答為什麼 ChatGPT 厲害、Nano Banana 改圖強、何時開始談 AI 代理；故事先行、白話零公式、圖為自製 SVG 示意，",
        "原文／官方來源連結放在每篇頁尾小字。含兩篇批判線與多個產品／現象／能力節點，及 1950 年代起的源頭節點。",
        "",
    ]
    for idx, (name, years, _color, _q, _st) in enumerate(ERAS):
        lines.append("### %s（%s）" % (name, years))
        lines.append("")
        for pp in [x for x in PAPERS if x["era"] == idx]:
            lines.append("- %d %s（`papers/%s.html`）：%s" % (pp["year"], pp["nick"], pp["slug"], pp["one"]))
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
    import sys
    force = "--force" in sys.argv
    assert len(LABS) == 36, "基礎產生器 lab 數應為 36，實際 %d" % len(LABS)
    slugs = [l["slug"] for l in LABS]
    assert len(set(slugs)) == len(slugs), "slug 重複"
    for code, _n, _s, _c, _soft in CATS:
        if code in "ABCDEF":
            n = sum(1 for l in LABS if l["cat"] == code)
            assert n == 6, "分類 %s 應為 6 個，實際 %d" % (code, n)
    assert len(PAPERS) == 51, "脈絡節點應為 51 個，實際 %d" % len(PAPERS)
    pslugs = [pp["slug"] for pp in PAPERS]
    assert len(set(pslugs)) == len(pslugs), "論文 slug 重複"
    for pp in PAPERS:
        for slug in pp["labs"]:
            assert slug in slugs, "論文 %s 連到不存在的 lab %s" % (pp["slug"], slug)
    if not force:
        print("[安全攔截] 目前公開站含有以下手動維護／升級頁面，直接覆寫會遺失改動：")
        print("  - 獨立擴充 Lab (%d): %s" % (len(STANDALONE_LAB_SLUGS), ", ".join(STANDALONE_LAB_SLUGS)))
        print("  - 獨立頁面: %s" % ", ".join(STANDALONE_PAGES))
        print("  - 受保護升級 Lab: %s" % ", ".join(PROTECTED_LAB_SLUGS))
        print("若已確認並備份差異，請加上 --force 執行。")
        return
    os.makedirs(os.path.join(ROOT, "labs"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "papers"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    def write(path, content):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("wrote", os.path.relpath(path, ROOT))
    write(os.path.join(ROOT, "assets", "lab.css"), CSS.strip() + "\n")
    write(os.path.join(ROOT, "assets", "lab.js"), LAB_JS.strip() + "\n")
    write(os.path.join(ROOT, "index.html"), render_index())
    for l in LABS:
        if l["slug"] in PROTECTED_LAB_SLUGS:
            print("skipped protected lab:", l["slug"])
            continue
        write(os.path.join(ROOT, "labs", l["slug"] + ".html"), render_lab(l))
    write(os.path.join(ROOT, "papers.html"), render_papers_index())
    for pp in PAPERS:
        write(os.path.join(ROOT, "papers", pp["slug"] + ".html"), render_paper(pp))
    write(os.path.join(ROOT, "README.md"), render_readme())
    print("done: %d generated labs + %d standalone labs + %d timeline nodes" % (len(LABS), len(STANDALONE_LAB_SLUGS), len(PAPERS)))

if __name__ == "__main__":
    main()
