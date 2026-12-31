/* CAVEDU AI Literacy big easter egg B: 阿吉金句抽卡.
   Loaded by assets/lab.js on labs/*.html pages only.
   Unlock: visit 10 different labs (tracked in localStorage, shown once
   automatically; afterwards a floating button reopens it anytime).
   Quote pool: only Tseng's own 上課金句 / 人生感觸 from
   ~/workspace/ajige-quotes/quotes.json (127 entries) — entries attributed
   to others, retold quotes, and unconfirmed-authorship entries excluded.
   Pool size: 97. Card download is rendered locally on a <canvas>. */
(function () {
  'use strict';
  var QUOTES = [
 {
  "q": "不滿意的地方，就有價值去解決",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "技術價值體現於它能解決的問題",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "保持彈性，不願意擁抱新工具的人才會被淘汰",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "新興科技 – 每天在發生(別怕)",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "AI – 更厲害的資料處理技術(還是比不上人腦)",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "科技、倫理、隱私 – 凡事都有正反",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "學習\n資料由多到少\n推論、歸納\n處理未知狀況 – 快問快答",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "生成\n資料由少變多\n有點像又不能完全一樣\n運算量更大 – 寫作文",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "微型機器學習 – 賦予資料更多意義",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "賦予傳統感測器全新意義",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "讓課堂中多次修改/重新訓練/測試成為可能",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "tinyML 這個主題真的很酷",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "接受啦！哪次不接受！\n這是成長的養分。",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "電腦可否超越”聽命行事”的侷限，\n自行學會：如何完成被交付的任務？",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "這個有現成語法不要自己硬幹",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "latent_dim = 16 就是腦容量\n降低腦容量(latent長度)會使得學習效果變差",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "生成網路\n以假亂真",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "深度卷積不要訓練了，沒有意義",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "圍棋輸了，那來單挑星海爭霸!",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "流暢不等於正確：講得順，不代表講得對",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "重要數值自行重算，不要只信 AI 的答案",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "檢核：逐項核對來源，不把推論當原文",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "依題目表現安排補救，不由分數推斷人格",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "記憶：保留必要脈絡，不等於永遠正確",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "關掉對話框，它還在工作",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "權限是你給的：看什麼、連什麼、動什麼",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "不能把草稿當發布\n不能把計畫當完成\n以網址與結果驗證",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "AI 負責協助，教師負責判斷。",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "有了Google之後，大家比的是誰會找資料，有了 ChatGPT 之後，比的是誰會問問題",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "不用擔心AI取代你，要擔心會用AI的人取代你",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "你，到底喜歡什麼？\n\n你，想要解決什麼問題？\n\n你，有多想要解決這個問題？\n\n然後，找到出路",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "堅持核心競爭力，不要放棄思考",
  "s": "上課金句",
  "c": "AI與學習態度",
  "sub": "孩子們是新技術原生代，我還比較擔心我自己"
 },
 {
  "q": "目前沒有全方位的 AI，至少今天沒有 (strong AI)",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "到底要解決什麼問題？哪些問題有被解決的價值？",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "例如：改今天的投影片啊...",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "各種緊急但沒那麼重要的事情",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "大型語言模型最初的目的是翻譯，本質上是文字接龍，還有相當多技術問題要克服",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "很多工具早就有了，生成式 AI 只是推了一把",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "可別什麼都推給 AI",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "但這些東西，現在已經全部變成 skill 了",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "最頂尖的人才，只是在加速蒸餾自己",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "AI 是雙面刃",
  "s": "上課金句",
  "c": "AI與學習態度",
  "sub": "享受效率，更要守住「資安」底線"
 },
 {
  "q": "有GPS和Google maps ，不代表人類從此之後不再需要會看地圖和會分辨東西南北；寫程式／軟體設計，現在有 AI Coding 工具之後，也是一樣的道理。",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "我在學習深度學習等這個領域，一開始真的非常痛苦\n好比說你要拼個一千片拼圖，當你只有幾十片的時侯，根本不知道所謂何事\n但慢慢累積到幾百片之後\n甚至，出現了新的拼圖的時候，我也更有感覺，這片「應該可以放在這裡」\n感恩，給可能投入這個領域的朋友，共勉",
  "s": "上課金句",
  "c": "學習態度"
 },
 {
  "q": "只有時間不能壓縮",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "以前上課老師在閒聊他們的當年求學創業人生抉擇的，都會覺得幹嘛浪費時間聽你鬼扯\n現在才知道那時候是我最接近高知識高成就族群的時候，能從他們身上摸到哪怕一點少走彎路的機會都值萬金\n可惜我不懂\n差別在於我現在對學生講，情境互換，但我遠不是什麼人生勝利組",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "有一天，你會在毫無察覺的情況下，做完人生中的某件事最後一次。\n……\n那些曾經被我們視為平凡的日常，往往會在失去以後，成為最想念的回憶",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "因為算力提升使得執行多模態模型於邊緣端執行成為可行，帶來機器人執行效果的提升與使用情境的多樣化。這樣子的代價是值得的。再者機器人或是互聯網終端節點可透過訊息共享來達到更好的協作效果（火影忍者梗）",
  "s": "上課金句",
  "c": "Physical AI"
 },
 {
  "q": "科技在進步，越要反思人的本質",
  "s": "上課金句",
  "c": "教學哲學",
  "sub": "AI 是科技嗎？不是，是科技學著當人。"
 },
 {
  "q": "AI 工具，讓我們對於時間的˙認知變得扭曲",
  "s": "上課金句",
  "c": "人生與工作",
  "sub": "你是不是連五分鐘都不願意等？"
 },
 {
  "q": "書籍最大的敵人或許不是電子閱讀或社群媒體。我感覺到這個時代越來越急著給出答案。\n\n閱讀之所以珍貴，正因為它願意花上幾百頁去理解一件事、一個人、一段人生。這種速度，恰好與現在的世界背道而馳。",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "不用急著問：\n現在最厲害的 AI 代理是誰？",
  "s": "上課金句",
  "c": "AI與學習態度",
  "sub": "2025年底之前，所有 AI 服務都必定是代理"
 },
 {
  "q": "但我們對於代理的憂慮在於 > 有權無責",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "我們還不識字的時候，難道就沒有學習了嗎？",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "文字是人類對現實世界的高度抽象壓縮，丟失了 99% 的物理細節。",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "這些東西居然是基礎了...",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "右邊生成錯誤(我故意留下來的)",
  "s": "上課金句",
  "c": "教學哲學",
  "sub": "呼應目前圖像生成上仍有些不完美\n但真的已經非常厲害"
 },
 {
  "q": "不知道AI能做到什麼？問就對了",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "只有時間是公平的",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "哪件事讓你真的省下時間？",
  "s": "上課金句",
  "c": "解決問題"
 },
 {
  "q": "這麼多 AI，你認得幾個？\n到最後還是在於資料與黏著度",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "programming 已是文化遺產",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "目前，AI還沒辦法代替你去坐牢",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "AI 一口氣解掉數百道數學難題，然後就沒有然後了",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "AI 產出需要人的判斷",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "你想讓它完成什麼？\n你要如何證明它做到了？",
  "s": "上課金句",
  "c": "解決問題",
  "sub": "Agent 協助把實作接上量測\n開發者用證據決定下一步"
 },
 {
  "q": "機器人不一定要是人形，但人形機器人可以直接融入我們的生活環境",
  "s": "上課金句",
  "c": "AI與機器人",
  "sub": "精密早已不是問題，容錯度才是 AI 派上用場的地方"
 },
 {
  "q": "算力的提升與需求相輔相成，要到某個甜蜜點才會促成更多可能性",
  "s": "上課金句",
  "c": "AI與機器人",
  "sub": "智慧型手機，或所謂行動通訊，就是這樣\n邊緣運算催生了可攜式應用"
 },
 {
  "q": "學習現在就開始！",
  "s": "上課金句",
  "c": "學習態度"
 },
 {
  "q": "機器人本身不是重點，Data + Policy 才是 LeRobot 的核心。",
  "s": "上課金句",
  "c": "AI與機器人",
  "sub": "資料收集超級麻煩，所以希望大家一起貢獻！"
 },
 {
  "q": "物理傷害沒有 ctrl Z",
  "s": "上課金句",
  "c": "AI與機器人",
  "sub": "agent 擁有物理實體（就是機器人啦），而惡意指令或幻覺轉為真實動作時，可能造成設備損壞或人員傷亡。"
 },
 {
  "q": "AI 越來愈厲害：同一句話，今年比去年的效果更好 (人也是如此)",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "不知道怎麼描述？AI 教你",
  "s": "上課金句",
  "c": "AI與學習態度",
  "sub": "我覺得是最重要的功能了"
 },
 {
  "q": "生成圖片不希奇了，現在講的是整合！",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "革命性破壞 - 會被巨頭踩死，又不能不跟...",
  "s": "上課金句",
  "c": "人生與工作"
 },
 {
  "q": "但，到時候上台還是你",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "都要再修，只有更好，沒有最好",
  "s": "上課金句",
  "c": "教學哲學",
  "sub": "但時間到你還是會畢業"
 },
 {
  "q": "最頂尖的人開發出最頂尖的 AI，然後回家吃自己",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "思考：哪些工作，AI 還進不來，你還有一點時間？",
  "s": "上課金句",
  "c": "人生與工作"
 },
 {
  "q": "其實你... 也沒那麼多東西需要 7/24 去跑...",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "代理 = 服務",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "AI代理\n\n串聯各種服務",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "萬物都可模擬(?)",
  "s": "上課金句",
  "c": "AI與機器人"
 },
 {
  "q": "經索引之後就是AI的養分！",
  "s": "上課金句",
  "c": "AI與學習態度"
 },
 {
  "q": "頻寬足夠、算力足夠，多機器人(節點) 當然可透過物聯網架構來共享資訊",
  "s": "上課金句",
  "c": "AI與機器人",
  "sub": "再者，機器人想要把攝影機裝在哪裡都可以，更多台也可以！"
 },
 {
  "q": "大家先穩一下",
  "s": "上課金句",
  "c": "幽默梗句"
 },
 {
  "q": "想什麼就講，不用擔心",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "重點不是我知道或是用過多少AI工具，而是我對社會人文的關心，以及對於新技術所應該保持的開放態度",
  "s": "上課金句",
  "c": "教學哲學"
 },
 {
  "q": "2021 12月底我對自己說的\n今年刷一下就過了我也即將邁入人生下半場很多事情在這一兩年的變化出乎意料的快結婚依晴小孩子要出生\n我覺得我喜歡教學這個心情是沒有變的真的要說投資報酬率的話教書應該是很低的吧，在北科教快四年了他科也要教一年如果很多不同的學生來來去去有時候會想說以後在路上他們會跟我打個招呼嗎\n前兩天回政大去演講\n喜歡的事情還是要用力做",
  "s": "人生感觸",
  "c": "教學與人生"
 },
 {
  "q": "CAVEDU教育團隊即將邁入第12年，這是我們所寫或翻譯的書，有些書一下子找不到了，有點可惜。其中是否有一本書曾經幫助您完成了某個專題？如果有的話，實在是非常感謝。\n第一本書「機器人新世界，NXC與NXT」，是我剛退伍的時候，想要滿足樂高NXT主機的進階玩家們，所以與宗翰、俊宇寫了這本書。當年的自己，有中二有熱情，書中也都是各種驚嘆號。也首次經歷到怎麼校稿都會漏看的漩渦，對於不是很細心的我來說，確實是個挑戰。\n一路見證了台灣科技教育的發展過程吧，手機app、嵌入式開發板、maker、物聯網、大數據到現在無所不在的AI，我們都試著推出合適的課程給有需要的學習者。2019年出版了[實戰AI資料導向式學習]，把CAVEDU對於AI深度學習機器人的期待匯集在這本書裡。\n2021 的新出版計畫已經啟動，把我們對於NVIDIA Jetson Nano 的研究成果彙集成冊，延續前一本[實戰AI資料導向式學習]，這本在專題應用上更全面也更好玩，推薦給對於AI、機器人與影像辨識有興趣的讀者們。",
  "s": "人生感觸",
  "c": "教學與人生"
 },
 {
  "q": "老師您好：\n\n我是CAVE阿吉，冒昧寫本信是想與老師分享我們近期的活動，並希望有機會到貴校辦理相關研習。\n\n這兩年來互動與數位創作的主題相當熱門，我們投身這個領域之後發現了許多不同於以往機器人的有趣應用，老師也可從以下研習主題中看到我們的轉變。\n\n9/29 是CAVE-day，我們比照今年五月台灣首次舉辦的 Maker Faire 自造者大會，以同樂分享的概念讓好朋友們齊聚一堂，有競賽也有創意賽，更有擺攤親子同樂會，歡迎老師與同學大駕光臨。或是老師有意願在貴校辦一場類似這樣的活動的話，我們也非常樂意配合。\n\n謹附近期研習主題如下，點選連結可以看活動內容說明，我們在台北都是辦理一天六小時的研習，可配合老師的需求來增加天數，可配合學校來辦理，還請老師不吝與我們聯絡，期待與您相見。\n\n1. 樂高EV3機器人開箱會\n2. Raspberry Pi 嵌入式開發板研習營（照片）\n3. LabVIEW 高階圖控介面結合 Arduino 研習營（照片）\n4. Processing 互動媒體結合Arduino 與 Android智慧型手機研習營（照片）\n5. Google 雲端 API 應用與機器人控制研習營\n6. Google Android ADK / Arduino機器人研習營\n7. Processing / Kinect 視覺互動研習營\n8. Arduino藍牙遙控機器人研習營（照片）\n\n敬祝安好\nCAVE 阿吉\n--\nCAVE 教育團隊 / CAVE Education\n曾吉弘 David Tseng\nEmail: nissin@cavedu.com\nOfficial website: http://www.cavedu.com\nApp Inventor 中文學習網: http://www.appinventor.tw",
  "s": "人生感觸",
  "c": "教學與人生"
 },
 {
  "q": "這個合唱團我唱了20幾年，但是小孩子出生之後就沒什麼唱了，這也是很大的取捨吧。為了要顧到自己的興趣，其實也是要付出很多東西呢。",
  "s": "人生感觸",
  "c": "取捨"
 },
 {
  "q": "誰愛你，就看他願不願意把時間給你，因為時間最為寶貴且無法分割",
  "s": "人生感觸",
  "c": "人生與工作"
 },
 {
  "q": "該學的是怎麼精準的叫 AI 做。\n成績好的「溝通一次」圖面就好了，成績差的要來回好多次……\n這個跟 AI 溝通能力的人，將是有無工作的關鍵。",
  "s": "上課金句",
  "c": "AI趨勢"
 },
 {
  "q": "AI 已經很強了，真正慢的是大家還沒真的用起來。等到每個人手上都有一堆 agent 幫忙做事，缺的就不是做事的人，是知道要做什麼的人。公司以後同時管一堆機器人和 agent，真的出事，機器不會出來負責，最後還是找人——那個人要顧風險、顧法規，還要顧公司自己的 know-how。現在是 AI 興起的時代，這些問題還在等一個更好的處理方式。",
  "s": "人生感觸",
  "c": "AI與學習態度"
 },
 {
  "q": "傻傻累積是我們的特色，趁機學新技術也是挺好的。",
  "s": "人生感觸",
  "c": "工作態度"
 },
 {
  "q": "珍惜現在還有人會找我去上課，要珍惜知識還可以變現，之後都被 AI 賺走了。",
  "s": "人生感觸",
  "c": "工作態度"
 }
];

  var KEY = 'cavedu-ai-literacy-ajige-quote-v1';
  var NEED = 10;
  var slug = (location.pathname.split('/').pop() || '').replace(/\.html$/, '');
  var direct = new URLSearchParams(location.search).get('egg') === '1';
  if ((!slug && !direct) || new URLSearchParams(location.search).get('embed') === '1') return;

  function load() {
    try {
      var d = JSON.parse(localStorage.getItem(KEY) || '{}');
      if (!Array.isArray(d.visited)) d.visited = [];
      return d;
    } catch (e) { return { visited: [] }; }
  }
  function save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }

  var state = load();
  if (slug && slug !== 'index' && state.visited.indexOf(slug) === -1) state.visited.push(slug);
  var justUnlocked = state.visited.length >= NEED && !state.shown;
  if (state.visited.length >= NEED) state.unlocked = true;
  save(state);

  var current = -1;
  function draw() {
    var i;
    do { i = Math.floor(Math.random() * QUOTES.length); }
    while (QUOTES.length > 1 && i === current);
    current = i;
    return QUOTES[i];
  }

  function esc(t) {
    return String(t).replace(/[&<>"']/g, function (m) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m];
    });
  }

  function wrapLines(g, text, maxW) {
    var lines = [];
    String(text).split('\n').forEach(function (para) {
      if (!para.trim()) { lines.push(''); return; }
      var line = '';
      Array.from(para).forEach(function (ch) {
        if (line && g.measureText(line + ch).width > maxW) { lines.push(line); line = ch; }
        else line += ch;
      });
      if (line) lines.push(line);
    });
    while (lines.length && lines[0] === '') lines.shift();
    while (lines.length && lines[lines.length - 1] === '') lines.pop();
    return lines;
  }

  function downloadCard(item) {
    var W = 1080, pad = 100, maxW = W - pad * 2;
    var probe = document.createElement('canvas').getContext('2d');
    var size = 30, lines = [], subLines = [];
    for (var s = 66; s >= 28; s -= 2) {
      probe.font = '700 ' + s + 'px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
      lines = wrapLines(probe, item.q, maxW);
      size = s;
      if (lines.length * s * 1.45 <= 760) break;
    }
    var subSize = Math.max(26, Math.round(size * 0.52));
    if (item.sub) {
      probe.font = '400 ' + subSize + 'px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
      subLines = wrapLines(probe, item.sub, maxW);
    }
    var bodyH = lines.length * size * 1.45 + (subLines.length ? 36 + subLines.length * subSize * 1.5 : 0);
    var H = Math.max(1350, Math.round(430 + bodyH + 260));
    var c = document.createElement('canvas');
    c.width = W; c.height = H;
    var g = c.getContext('2d');
    var grad = g.createLinearGradient(0, 0, W, H);
    grad.addColorStop(0, '#2e1065'); grad.addColorStop(0.55, '#6d28d9'); grad.addColorStop(1, '#be185d');
    g.fillStyle = grad; g.fillRect(0, 0, W, H);
    g.fillStyle = 'rgba(255,255,255,0.08)';
    g.beginPath(); g.arc(W - 90, 120, 230, 0, 6.2832); g.fill();
    g.beginPath(); g.arc(60, H - 90, 190, 0, 6.2832); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 3;
    g.strokeRect(36, 36, W - 72, H - 72);
    g.textAlign = 'left'; g.fillStyle = '#fde68a';
    g.font = '700 40px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    g.fillText('🦆 阿吉金句抽卡', pad, 150);
    g.fillStyle = 'rgba(255,255,255,0.85)';
    g.font = '400 32px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    g.fillText(item.s + (item.c ? ' · ' + item.c : '') + '　探索 ' + state.visited.length + ' 個 lab 解鎖', pad, 212);
    g.fillStyle = '#ffffff';
    g.font = '700 ' + size + 'px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    var y = 320;
    lines.forEach(function (ln) { y += size * 1.45; if (ln) g.fillText(ln, pad, y); });
    if (subLines.length) {
      y += 36; g.fillStyle = '#ede9fe';
      g.font = '400 ' + subSize + 'px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
      subLines.forEach(function (ln) { y += subSize * 1.5; if (ln) g.fillText(ln, pad, y); });
    }
    g.textAlign = 'right'; g.fillStyle = '#fde68a';
    g.font = '700 44px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    g.fillText('— 阿吉老師', W - pad, H - 170);
    g.fillStyle = 'rgba(255,255,255,0.8)';
    g.font = '400 30px "Noto Sans TC","PingFang TC","Microsoft JhengHei",sans-serif';
    g.fillText('CAVEDU AI 素養 Playground · happy building!', W - pad, H - 105);
    var a = document.createElement('a');
    a.download = 'ajige-quote-card.png';
    a.href = c.toDataURL('image/png');
    document.body.appendChild(a); a.click(); a.remove();
  }

  var overlay = null;
  function close() { if (overlay) { overlay.remove(); overlay = null; } }
  function open() {
    close();
    var item = draw();
    overlay = document.createElement('div');
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', '阿吉金句抽卡');
    overlay.style.cssText = 'position:fixed;inset:0;z-index:99999;display:flex;align-items:center;justify-content:center;padding:1rem;background:rgba(20,8,40,.62);box-sizing:border-box';
    overlay.innerHTML =
      '<div style="max-width:560px;width:100%;max-height:92vh;overflow:auto;border-radius:20px;padding:1.6rem 1.6rem 1.3rem;color:#fff;box-sizing:border-box;' +
      'background:linear-gradient(140deg,#2e1065,#6d28d9 55%,#be185d);box-shadow:0 24px 70px rgba(0,0,0,.45);font-family:\'Noto Sans TC\',\'PingFang TC\',\'Microsoft JhengHei\',sans-serif">' +
      '<div style="display:flex;justify-content:space-between;align-items:start;gap:1rem">' +
      '<div><div style="font-size:1.25rem;font-weight:800;color:#fde68a">🦆 阿吉金句抽卡</div>' +
      '<div style="font-size:.85rem;opacity:.88;margin-top:.25rem">大彩蛋解鎖！你已探索 ' + state.visited.length + ' 個不同的 lab 🎉</div></div>' +
      '<button type="button" data-act="close" aria-label="關閉" style="flex:none;border:1px solid rgba(255,255,255,.5);background:rgba(255,255,255,.14);color:#fff;border-radius:999px;width:2.2rem;height:2.2rem;font-size:1.05rem;cursor:pointer">✕</button></div>' +
      '<div data-role="meta" style="margin-top:1.1rem;font-size:.85rem;color:#ede9fe"></div>' +
      '<div data-role="quote" style="margin-top:.5rem;font-size:1.45rem;font-weight:700;line-height:1.65;white-space:pre-wrap"></div>' +
      '<div data-role="sub" style="margin-top:.7rem;font-size:1rem;line-height:1.6;color:#ede9fe;white-space:pre-wrap"></div>' +
      '<div style="text-align:right;margin-top:1rem;font-weight:700;color:#fde68a">— 阿吉老師</div>' +
      '<div style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1.2rem">' +
      '<button type="button" data-act="again" style="flex:1;min-width:8rem;border:0;border-radius:999px;padding:.75rem 1rem;font-size:1rem;font-weight:800;cursor:pointer;background:#fde68a;color:#3b0764">🎲 再抽一張</button>' +
      '<button type="button" data-act="png" style="flex:1;min-width:8rem;border:1px solid rgba(255,255,255,.6);border-radius:999px;padding:.75rem 1rem;font-size:1rem;font-weight:700;cursor:pointer;background:rgba(255,255,255,.14);color:#fff">⬇️ 下載 PNG 卡</button>' +
      '<button type="button" data-act="close" style="border:1px solid rgba(255,255,255,.6);border-radius:999px;padding:.75rem 1.1rem;font-size:1rem;cursor:pointer;background:transparent;color:#fff">關閉</button>' +
      '</div></div>';
    function render(it) {
      overlay.querySelector('[data-role="meta"]').textContent = it.s + (it.c ? ' · ' + it.c : '');
      overlay.querySelector('[data-role="quote"]').textContent = it.q;
      var sub = overlay.querySelector('[data-role="sub"]');
      sub.textContent = it.sub || '';
      sub.style.display = it.sub ? '' : 'none';
    }
    render(item);
    overlay.addEventListener('click', function (e) {
      if (e.target === overlay) { close(); return; }
      var btn = e.target.closest('[data-act]');
      if (!btn) return;
      var act = btn.getAttribute('data-act');
      if (act === 'close') close();
      else if (act === 'again') { item = draw(); render(item); }
      else if (act === 'png') downloadCard(item);
    });
    document.body.appendChild(overlay);
    var first = overlay.querySelector('[data-act="again"]');
    if (first) first.focus();
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

  function mountButton() {
    if (document.getElementById('ajigeQuoteBtn')) return;
    var b = document.createElement('button');
    b.id = 'ajigeQuoteBtn'; b.type = 'button';
    b.textContent = '🦆 阿吉金句抽卡';
    b.title = '已解鎖大彩蛋：再抽一張阿吉金句';
    b.style.cssText = 'position:fixed;right:1rem;bottom:1rem;z-index:99998;border:0;border-radius:999px;padding:.65rem 1rem;font-weight:800;cursor:pointer;color:#3b0764;background:#fde68a;box-shadow:0 8px 24px rgba(0,0,0,.3);font-family:\'Noto Sans TC\',\'PingFang TC\',\'Microsoft JhengHei\',sans-serif';
    b.addEventListener('click', open);
    document.body.appendChild(b);
  }

  function start() {
    if (!state.unlocked && !direct) return;
    mountButton();
    if (direct) { setTimeout(open, 300); return; }
    if (justUnlocked) {
      state.shown = true; save(state);
      setTimeout(open, 600);
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
