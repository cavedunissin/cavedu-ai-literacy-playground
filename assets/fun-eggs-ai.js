/* CAVEDU AI Literacy per-lab mischievous easter eggs (daily batches).
   Loaded by assets/lab.js on labs/*.html pages only.
   A lab counts as done only when its entry below exists AND its button
   was verified to trigger on the public page. Effects are reversible /
   auto-reverting and never touch lab state. Button mounts in its own row
   under .blurb so mobile header buttons stay horizontal. */
(() => {
  if (new URLSearchParams(location.search).get('embed') === '1') return;
  const slug = (location.pathname.split('/').pop() || '').replace(/\.html$/, '');

  // Batch 2026-12-23: AI literacy catalog #1-25. Themes rotate per lab
  // (duck fall / boom / Saint-Seiya-style cloth / Iron-Man-style HUD /
  // neon / jelly / particle rain) — not one gag repeated.
  const EGGS = {
    'training-data-bias': { label: '🦆 資料組成鴨子雨', sound: 'quack', effect: 'rain', glyphs: ['🦆', '📊', '⚖️', '✨'], quote: '訓練資料裡缺了誰，模型就對誰瞎！鴨子雨裡一隻都不能少 🦆📊' },
    'draw-decision-boundary': { label: '🌈 決策邊界霓虹塗鴉', sound: 'laser', effect: 'neon', quote: '邊界畫得再彎，霓虹一開全現形！過彎貼訓練點就是過擬合前兆 🌈' },
    'overfitting': { label: '🍮 背答案果凍腦', sound: 'boing', effect: 'jelly', quote: '訓練題全背下來、ㄉㄨㄞ ㄉㄨㄞ 的腦袋，遇到新題目直接當機 🍮📚' },
    'feature-selection': { label: '🦆 特徵選錯鴨子跌倒', sound: 'fall', effect: 'fall', quote: '拿鞋子顏色預測成績？鴨子一腳踩空跌倒，特徵選錯全盤皆錯 🦆👟' },
    'label-noise': { label: '🏷️ 標籤貼錯滿天飛', sound: 'quack', effect: 'rain', glyphs: ['🏷️', '🐱', '🐶', '❓'], quote: '貓被標成狗、狗被標成貓！標籤雨下完，模型開始懷疑人生 🏷️' },
    'data-leakage': { label: '💥 偷看答案大爆炸', sound: 'boom', effect: 'boom', quote: '砰！答案洩漏進訓練資料，準確率 100% 是假的（卡通版，馬上復原）💥👀' },
    'next-token-prediction': { label: '🔤 Token 猜猜雨', sound: 'chime', effect: 'rain', glyphs: ['🔤', '✨', '🎲', '🦆'], quote: '下一個字是擲骰子加機率！溫度一高，鴨子都變詩人 🔤🎲' },
    'temperature-sampling': { label: '🌀 溫度旋鈕大迴旋', sound: 'boing', effect: 'spin', quote: 'Temperature 拉滿！回答從嚴謹論文轉成即興饒舌，轉一圈冷靜一下 🌀🌡️' },
    'token-cost': { label: '✂️ Token 切切樂金幣雨', sound: 'chime', effect: 'rain', glyphs: ['🪙', '✂️', '🔤', '💸'], quote: '中文切得比英文碎，帳單就比別人貴！金幣雨下的是你的錢包 ✂️🪙' },
    'context-window': { label: '🦆 記憶鴨子跌倒', sound: 'fall', effect: 'fall', quote: '對話太長啦！最早那句被擠出 context，鴨子忘記自己為什麼跌倒 🦆💭' },
    'prompt-specificity': { label: '🦾 具體 Prompt HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：目標、格式、範例、限制全鎖定，模糊 prompt 已被擊落！' },
    'hallucination-check': { label: '✨ 查證聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！引用查證聖衣著裝，假文獻無所遁形 ✨🔎' },
    'resolution-recognition': { label: '🍮 馬賽克果凍臉', sound: 'boing', effect: 'jelly', quote: '解析度砍到剩馬賽克，臉ㄉㄨㄞ 成一團，辨識率跟著融化 🍮🖼️' },
    'precision-recall-threshold': { label: '⚖️ 門檻拉鋸大搖晃', sound: 'boom', effect: 'shake', quote: '門檻拉高漏抓、拉低誤報！Precision 和 Recall 左右搖到頭暈 ⚖️' },
    'speech-noise': { label: '🎤 噪音鴨叫派對', sound: 'quack', effect: 'rain', glyphs: ['🎤', '🔊', '🦆', '🎵'], quote: '背景一吵，語音辨識就把「鴨子」聽成「襪子」啦 🎤🦆' },
    'ocr-degradation': { label: '✍️ 手寫潦草鴨子跌倒', sound: 'fall', effect: 'fall', quote: '字跡潦草到 OCR 直接跌倒！「己」和「已」傻傻分不清楚 ✍️🦆' },
    'deepfake-verification': { label: '✨ 深偽鑑識聖衣', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！鑑識聖衣著裝，眨眼頻率和光影破綻全現形 ✨🎭' },
    'recommender-bubble': { label: '🫧 推薦泡泡大迴旋', sound: 'boing', effect: 'spin', quote: '只看同溫層，泡泡越轉越厚！轉一圈出去透透氣 🫧🌀' },
    'headline-spin': { label: '💥 標題大爆炸', sound: 'boom', effect: 'boom', quote: '砰！「震驚！」標題炸開點閱，信任也一起炸沒了（卡通版）💥📰' },
    'chart-deception': { label: '📈 圖表霓虹騙局', sound: 'laser', effect: 'neon', quote: '座標軸一截斷，小差距變霓虹大峽谷！先看軸從哪裡開始 📈🌈' },
    'correlation-causation': { label: '🍦 冰淇淋溺水雨', sound: 'quack', effect: 'rain', glyphs: ['🍦', '🏊', '☀️', '🦆'], quote: '冰淇淋和溺水一起變多，兇手是夏天！相關不等於因果 🍦☀️' },
    'bayes-base-rate': { label: '🦆 陽性鴨子跌倒', sound: 'fall', effect: 'fall', quote: '檢測陽性先別慌！盛行率低的時候，假陽性比真病人還多 🦆🧪' },
    'search-ranking': { label: '🦾 搜尋排序 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：排序掃描完成，廣告和自然結果已分開標記！' },
    'mean-median': { label: '💰 老闆薪資雨', sound: 'chime', effect: 'rain', glyphs: ['💰', '🦆', '📊', '✨'], quote: '老闆一人把平均拉上天，員工的錢包還在地上！看中位數啦 💰🦆' },
    'quasi-identifier': { label: '🧩 個資拼圖大爆炸', sound: 'boom', effect: 'boom', quote: '砰！郵遞區號加生日加性別，拼圖拼出身分（卡通版，馬上復原）🧩💥' },
    // Batch 2026-12-24: remaining 18 (catalog #26-36 + 7 standalone).
    'fairness-metrics': { label: '⚖️ 公平指標大打架', sound: 'boom', effect: 'shake', quote: '兩個公平指標同時滿分？搖到頭暈也找不到全贏解，先講清楚你要哪種公平 ⚖️' },
    'face-recognition-threshold': { label: '🦾 人臉掃描 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：門檻掃描完成，誤認和漏認已分開標記，別只看一個數字！' },
    'phishing-red-flags': { label: '🚩 紅旗滿天飛', sound: 'quack', effect: 'rain', glyphs: ['🚩', '🎣', '📩', '🦆'], quote: '催你匯款又不讓你查證？紅旗雨下好下滿，先停下來打官方電話 🚩🎣' },
    'copyright-citation': { label: '✨ 引用聖衣著裝', sound: 'cloth', effect: 'cloth', quote: '燃燒吧小宇宙！出處聖衣著裝，AI 生成和改寫都要標示清楚 ✨📚' },
    'academic-integrity': { label: '🛡️ 誠信護盾霓虹秀', sound: 'laser', effect: 'neon', quote: '可用、需揭露、不可用，霓虹一照分級現形！交作業前先對一次 🛡️🌈' },
    'agent-loop': { label: '🌀 Agent 迴圈大迴旋', sound: 'boing', effect: 'spin', quote: 'plan→act→check 轉起來！把 check 關掉，錯誤就跟著一起轉大圈 🌀🤖' },
    'task-decomposition': { label: '🧩 任務拆解拼圖雨', sound: 'chime', effect: 'rain', glyphs: ['🧩', '📋', '➡️', '🦆'], quote: '大任務拆成小拼圖！誰等誰先講清楚，總時間才不會被依賴卡住 🧩' },
    'tool-selection': { label: '🦾 工具裝甲 HUD', sound: 'power', effect: 'ironman', quote: 'J.A.R.V.I.S.：計算配計算機、查證配搜尋，工具選錯裝甲再帥也沒用！' },
    'spec-acceptance': { label: '✅ 驗收清單雨', sound: 'chime', effect: 'rain', glyphs: ['✅', '📋', '🎯', '✨'], quote: '規格欄位補齊、驗收標準寫明，合格率才不會靠運氣 ✅🎯' },
    'human-approval-gates': { label: '🚧 核准閘門大搖晃', sound: 'boom', effect: 'shake', quote: '高風險動作先過人工閘門！閘門搖一搖，期望損失和延遲成本一起算 🚧' },
    'cost-speed-quality': { label: '💸 三角取捨金幣雨', sound: 'chime', effect: 'rain', glyphs: ['💸', '⚡', '🏆', '🦆'], quote: '又快又好又便宜？金幣雨提醒你：三個角通常只能先顧兩個 💸⚡' },
    'sampling-bias': { label: '🦆 問錯人鴨子跌倒', sound: 'fall', effect: 'fall', quote: '只問方便問到的人，民調直接跌倒！問誰，答案就偏向誰 🦆🗳️' },
    'error-bars': { label: '🍮 誤差線果凍晃', sound: 'boing', effect: 'jelly', quote: '數字不是一個點，是一段ㄉㄨㄞ ㄉㄨㄞ 的範圍！樣本越大晃得越小 🍮📏' },
    'chart-choice': { label: '📊 圖型霓虹換裝秀', sound: 'laser', effect: 'neon', quote: '長條比大小、折線看趨勢、圓餅看占比，霓虹換裝也要選對圖 📊🌈' },
    'percent-change': { label: '🦆 漲跌回不去跌倒', sound: 'fall', effect: 'fall', quote: '漲 50% 再跌 50%，鴨子跌回原地以下！百分比的基準不一樣啦 🦆📉' },
    'distribution-shape': { label: '🔔 分布形狀鈴鐺雨', sound: 'chime', effect: 'rain', glyphs: ['🔔', '📊', '🦆', '✨'], quote: '平均一樣、形狀天差地遠！鈴鐺雨下完，記得看偏斜和長尾 🔔📊' },
    'regression-to-mean': { label: '🍮 回歸平均果凍彈', sound: 'boing', effect: 'jelly', quote: '最差的一次之後彈回來，不一定是療法神奇，可能只是回歸平均 🍮↩️' },
    'model-scaling': { label: '💥 參數放大大爆炸', sound: 'boom', effect: 'boom', quote: '砰！參數從 1B 炸到 1T，能力、湧現和帳單一起放大（卡通版）💥🧠' },
    'ascii-animation': { label: '🦆 字元鴨子雨', sound: 'quack', effect: 'rain', glyphs: ['@', '#', '%', '🦆'], quote: '影像就是數字！鴨子拆成 @#% 還是鴨子，取樣太粗就只剩馬賽克 🦆🔤' }
  };

  const egg = EGGS[slug];
  if (!egg || document.querySelector('.ai-fun-egg-btn')) return;

  const st = document.createElement('style');
  st.textContent =
    '.ai-fun-egg-row{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}' +
    '.ai-fun-egg-btn{white-space:nowrap;flex:none;display:inline-flex;align-items:center;gap:6px;padding:6px 14px;border-radius:999px;background:rgba(15,23,42,.92);border:2px solid rgba(250,204,21,.65);color:#fef08a;font:700 13px "Noto Sans TC",sans-serif;cursor:pointer;transition:transform .15s,background .15s}' +
    '.ai-fun-egg-btn:hover{transform:translateY(-1px)}' +
    '.ai-fun-egg-btn.active{background:linear-gradient(135deg,#b45309,#facc15);color:#1c1917;border-color:#fef08a}' +
    '.ai-fun-toast{position:fixed;right:18px;bottom:24px;z-index:10000;max-width:min(340px,88vw);padding:11px 16px;border-radius:12px;background:#1e1330;border:1.5px solid #fbbf24;color:#ffffff;font-size:13.5px;font-weight:600;line-height:1.5;box-shadow:0 12px 32px rgba(0,0,0,.55);opacity:0;transform:translateY(8px);pointer-events:none;transition:opacity .18s,transform .18s}' +
    '.ai-fun-toast.show{opacity:1;transform:translateY(0)}' +
    '.ai-fun-particle{position:fixed;top:-28px;z-index:9998;pointer-events:none;font-size:22px;animation:ai-fun-fall 3s linear forwards}' +
    '@keyframes ai-fun-fall{to{transform:translateY(105vh) rotate(360deg);opacity:.2}}' +
    'body.ai-fun-neon canvas{filter:hue-rotate(155deg) saturate(1.5) contrast(1.08)}' +
    '.ai-fun-fall{animation:ai-fun-fallover 1.9s ease-in-out}' +
    '@keyframes ai-fun-fallover{0%{transform:rotate(0)}18%{transform:rotate(-7deg) translateY(4px)}32%{transform:rotate(72deg) translateY(26px)}55%{transform:rotate(78deg) translateY(30px)}72%{transform:rotate(-6deg)}86%{transform:rotate(3deg)}100%{transform:rotate(0)}}' +
    '.ai-fun-shake{animation:ai-fun-shake .7s ease-in-out}' +
    '@keyframes ai-fun-shake{0%,100%{transform:translate(0)}15%{transform:translate(-9px,5px) rotate(-1.2deg)}30%{transform:translate(8px,-6px) rotate(1.2deg)}45%{transform:translate(-7px,-4px)}60%{transform:translate(6px,5px)}78%{transform:translate(-3px,2px)}}' +
    '.ai-fun-jelly{animation:ai-fun-jelly .9s ease-in-out}' +
    '@keyframes ai-fun-jelly{0%,100%{transform:scale(1,1)}25%{transform:scale(1.04,.94)}50%{transform:scale(.96,1.05)}75%{transform:scale(1.02,.98)}}' +
    '.ai-fun-spin{animation:ai-fun-spin 1.1s ease-in-out}' +
    '@keyframes ai-fun-spin{0%{transform:rotate(0) scale(1)}55%{transform:rotate(300deg) scale(1.03)}100%{transform:rotate(360deg) scale(1)}}' +
    '.ai-fun-flash{position:fixed;inset:0;z-index:9997;pointer-events:none;background:radial-gradient(circle at 50% 45%,rgba(254,240,138,.95),rgba(249,115,22,.55) 42%,transparent 72%);animation:ai-fun-flash .65s ease-out forwards}' +
    '@keyframes ai-fun-flash{from{opacity:1}to{opacity:0}}' +
    '.ai-fun-bang{position:fixed;left:50%;top:42%;z-index:9999;pointer-events:none;font-size:96px;transform:translate(-50%,-50%);animation:ai-fun-pop .9s ease-out forwards}' +
    '@keyframes ai-fun-pop{0%{transform:translate(-50%,-50%) scale(.3);opacity:0}35%{opacity:1}100%{transform:translate(-50%,-58%) scale(1.5) rotate(10deg);opacity:0}}' +
    '.ai-fun-cloth-piece{position:fixed;z-index:9999;pointer-events:none;font-size:34px;filter:drop-shadow(0 0 10px gold);transition:all .85s cubic-bezier(.2,.9,.25,1.2)}' +
    '.ai-fun-cosmos{position:fixed;inset:0;z-index:9996;pointer-events:none;background:radial-gradient(circle at 50% 45%,rgba(250,204,21,.38),rgba(30,27,75,.35) 55%,transparent 78%);animation:ai-fun-flash 1.6s ease-out forwards}' +
    '.ai-fun-hud{position:fixed;inset:12px;z-index:9996;pointer-events:none;border:2px solid rgba(56,189,248,.75);border-radius:18px;box-shadow:inset 0 0 60px rgba(56,189,248,.25);color:#0284c7;font:700 13px monospace;padding:14px}' +
    '.ai-fun-reactor{position:fixed;left:50%;top:44%;z-index:9999;pointer-events:none;width:74px;height:74px;margin:-37px;border-radius:50%;background:radial-gradient(circle,#fff 0 18%,#bae6fd 32%,#0284c7 58%,transparent 72%);box-shadow:0 0 42px 14px rgba(56,189,248,.8);animation:ai-fun-pop 1.5s ease-out forwards}';
  document.head.append(st);

  const row = document.createElement('div');
  row.className = 'ai-fun-egg-row';
  const btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'ai-fun-egg-btn';
  btn.textContent = egg.label;
  btn.title = '惡趣味小彩蛋（可復原，不影響實驗）';
  row.append(btn);
  const blurb = document.querySelector('.blurb');
  if (blurb && blurb.parentNode) blurb.after(row);
  else (document.querySelector('main') || document.body).prepend(row);

  const toast = document.createElement('div');
  toast.className = 'ai-fun-toast';
  toast.setAttribute('role', 'status');
  document.body.append(toast);
  let toastTimer = null;
  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 3600);
  }

  let audioCtx = null;
  function tone(type, f0, f1, dur, gainVal, delay) {
    const t0 = audioCtx.currentTime + (delay || 0);
    const osc = audioCtx.createOscillator();
    const g = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(f0, t0);
    osc.frequency.exponentialRampToValueAtTime(Math.max(f1, 1), t0 + dur);
    g.gain.setValueAtTime(gainVal, t0);
    g.gain.exponentialRampToValueAtTime(0.001, t0 + dur + 0.02);
    osc.connect(g).connect(audioCtx.destination);
    osc.start(t0);
    osc.stop(t0 + dur + 0.04);
  }
  function playSound(kind) {
    try {
      audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
      if (audioCtx.state === 'suspended') audioCtx.resume();
      if (kind === 'quack') { tone('sawtooth', 340, 190, 0.11, 0.13, 0); tone('sawtooth', 340, 190, 0.11, 0.13, 0.15); }
      else if (kind === 'boom') tone('sine', 160, 38, 0.48, 0.3, 0);
      else if (kind === 'fall') { tone('triangle', 620, 140, 0.44, 0.15, 0); tone('sawtooth', 340, 190, 0.11, 0.12, 0.62); }
      else if (kind === 'cloth') [392, 523.25, 659.25, 783.99, 1046.5, 1318.5].forEach((f, i) => tone('triangle', f, f, 0.32, 0.13, i * 0.11));
      else if (kind === 'power') tone('sawtooth', 90, 720, 0.6, 0.1, 0);
      else if (kind === 'laser') tone('triangle', 880, 160, 0.24, 0.14, 0);
      else if (kind === 'boing') tone('sine', 180, 520, 0.2, 0.17, 0);
      else [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone('sine', f, f, 0.24, 0.11, i * 0.08));
    } catch (_) {}
  }

  function spawnParticle(glyphs) {
    const el = document.createElement('span');
    el.className = 'ai-fun-particle';
    el.textContent = glyphs[Math.floor(Math.random() * glyphs.length)];
    el.style.left = Math.random() * 94 + 2 + 'vw';
    el.style.animationDuration = 2.2 + Math.random() * 1.6 + 's';
    document.body.append(el);
    setTimeout(() => el.remove(), 4000);
  }

  let active = false;
  let rainTimer = null;
  btn.addEventListener('click', () => {
    const stage = document.querySelector('.panel') || document.querySelector('.ed-desk') || document.querySelector('canvas');
    playSound(egg.sound);

    if (egg.effect === 'boom' || egg.effect === 'fall' || egg.effect === 'shake' || egg.effect === 'jelly' || egg.effect === 'spin') {
      showToast(egg.quote);
      if (stage) {
        const cls = egg.effect === 'fall' ? 'ai-fun-fall'
          : egg.effect === 'jelly' ? 'ai-fun-jelly'
          : egg.effect === 'spin' ? 'ai-fun-spin' : 'ai-fun-shake';
        stage.classList.remove(cls);
        void stage.offsetWidth;
        stage.classList.add(cls);
        setTimeout(() => stage.classList.remove(cls), 2000);
      }
      if (egg.effect === 'boom') {
        const flash = document.createElement('div');
        flash.className = 'ai-fun-flash';
        const bang = document.createElement('div');
        bang.className = 'ai-fun-bang';
        bang.textContent = '💥';
        document.body.append(flash, bang);
        setTimeout(() => { flash.remove(); bang.remove(); }, 950);
        for (let i = 0; i < 10; i++) setTimeout(() => spawnParticle(['💥', '✨', '🦆', '⭐']), i * 70);
      }
      return;
    }

    active = !active;
    btn.classList.toggle('active', active);
    showToast(active ? egg.quote : '已恢復正常嚴肅科學家模式 🔬');

    if (egg.effect === 'neon') {
      document.body.classList.toggle('ai-fun-neon', active);
    } else if (egg.effect === 'rain') {
      clearInterval(rainTimer);
      if (active) {
        const glyphs = egg.glyphs || ['🦆', '✨', '⭐'];
        for (let i = 0; i < 10; i++) setTimeout(() => spawnParticle(glyphs), i * 90);
        rainTimer = setInterval(() => spawnParticle(glyphs), 450);
        setTimeout(() => { clearInterval(rainTimer); if (active) btn.click(); }, 6000);
      }
    } else if (active && egg.effect === 'cloth') {
      const glow = document.createElement('div');
      glow.className = 'ai-fun-cosmos';
      document.body.append(glow);
      setTimeout(() => glow.remove(), 1700);
      ['🪖', '🛡️', '⚜️', '✨', '👑', '🥾', '🧤', '⭐'].forEach((glyph, i) => {
        const el = document.createElement('span');
        el.className = 'ai-fun-cloth-piece';
        el.textContent = glyph;
        const ang = i / 8 * Math.PI * 2;
        el.style.left = 50 + Math.cos(ang) * 44 + 'vw';
        el.style.top = 45 + Math.sin(ang) * 40 + 'vh';
        document.body.append(el);
        requestAnimationFrame(() => {
          el.style.left = 50 + Math.cos(ang) * 7 + 'vw';
          el.style.top = 45 + Math.sin(ang) * 8 + 'vh';
          el.style.transform = 'scale(1.35) rotate(360deg)';
        });
        setTimeout(() => { el.style.opacity = '0'; }, 1050);
        setTimeout(() => el.remove(), 1500);
      });
    } else if (active && egg.effect === 'ironman') {
      const hud = document.createElement('div');
      hud.className = 'ai-fun-hud';
      hud.textContent = 'J.A.R.V.I.S. // ARC REACTOR 100% // TARGET LOCK';
      const reactor = document.createElement('div');
      reactor.className = 'ai-fun-reactor';
      document.body.append(hud, reactor);
      setTimeout(() => { hud.remove(); reactor.remove(); }, 2600);
    }
  });
})();
