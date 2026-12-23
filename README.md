# CAVEDU AI Literacy Playground

看懂 AI、查證 AI、安全地用 AI。對象：國中以上學生、教師、一般成人。

本站回答的問題：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用？
不訓練真模型、不需帳號、不需 API Key、無外部 CDN，純 HTML/CSS/JS，離線可跑。

六站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)、[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)、[AI 素養](https://cavedunissin.github.io/cavedu-ai-literacy-playground/)、[Maker](https://cavedunissin.github.io/cavedu-maker-playground/)、[AI Game](https://cavedunissin.github.io/cavedu-ai-game-playground/)、[Music](https://cavedunissin.github.io/cavedu-music-playground/)。

## 本機開啟

```bash
cd cavedu-ai-literacy-playground
python3 -m http.server 8000
# 瀏覽器開 http://localhost:8000
```

也可以直接用瀏覽器開 `index.html`（相對路徑連結皆可運作）。

## 重新產生靜態檔

```bash
python3 generate.py   # 資料驅動，可重跑，產出一致
```

首頁數字由產生器依清單填入 HTML。

## Lab 清單（43 個）

### A. 資料與學習（AI 怎麼學，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 訓練資料偏了，模型就偏了 | `labs/training-data-bias.html` | 12 分鐘 |
| 自己畫分類邊界 | `labs/draw-decision-boundary.html` | 12 分鐘 |
| 過擬合：背答案的學生 | `labs/overfitting.html` | 10 分鐘 |
| 特徵選錯，全盤皆錯 | `labs/feature-selection.html` | 10 分鐘 |
| 標籤標錯會怎樣 | `labs/label-noise.html` | 10 分鐘 |
| 資料洩漏：偷看答案 | `labs/data-leakage.html` | 10 分鐘 |

### B. 生成式 AI 與語言模型（模型怎麼生成，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 下一個字猜猜看 | `labs/next-token-prediction.html` | 12 分鐘 |
| Temperature 溫度旋鈕 | `labs/temperature-sampling.html` | 10 分鐘 |
| Token 怎麼切、怎麼算錢 | `labs/token-cost.html` | 10 分鐘 |
| Context Window 會忘記 | `labs/context-window.html` | 10 分鐘 |
| Prompt 具體度對照 | `labs/prompt-specificity.html` | 12 分鐘 |
| 幻覺與引用查證 | `labs/hallucination-check.html` | 15 分鐘 |

### C. 影像、聲音與多模態（AI 怎麼感知，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 解析度與辨識 | `labs/resolution-recognition.html` | 10 分鐘 |
| 信心門檻怎麼設 | `labs/precision-recall-threshold.html` | 15 分鐘 |
| 語音辨識與噪音 | `labs/speech-noise.html` | 10 分鐘 |
| OCR 與手寫 | `labs/ocr-degradation.html` | 10 分鐘 |
| 深偽查證流程 | `labs/deepfake-verification.html` | 15 分鐘 |
| 推薦系統怎麼推你 | `labs/recommender-bubble.html` | 12 分鐘 |

### D. 判斷與查證（數字素養，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 標題殺人法 | `labs/headline-spin.html` | 10 分鐘 |
| 圖表怎麼騙人 | `labs/chart-deception.html` | 12 分鐘 |
| 相關不等於因果 | `labs/correlation-causation.html` | 15 分鐘 |
| 檢測陽性≠真的有病 | `labs/bayes-base-rate.html` | 15 分鐘 |
| 搜尋結果排序 | `labs/search-ranking.html` | 12 分鐘 |
| 平均數的陷阱 | `labs/mean-median.html` | 10 分鐘 |

### E. 倫理、隱私與安全（安全地用，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 拼圖式個資外洩 | `labs/quasi-identifier.html` | 12 分鐘 |
| 公平指標互相打架 | `labs/fairness-metrics.html` | 15 分鐘 |
| 人臉辨識門檻 | `labs/face-recognition-threshold.html` | 12 分鐘 |
| 版權與引用 | `labs/copyright-citation.html` | 12 分鐘 |
| 學術誠信情境 | `labs/academic-integrity.html` | 12 分鐘 |
| 釣魚與 AI 詐騙 | `labs/phishing-red-flags.html` | 12 分鐘 |

### F. AI 代理（工作流與工具，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 任務拆解 | `labs/task-decomposition.html` | 15 分鐘 |
| 給 AI 的規格與驗收 | `labs/spec-acceptance.html` | 12 分鐘 |
| 工具選擇 | `labs/tool-selection.html` | 12 分鐘 |
| Agent 迴圈 | `labs/agent-loop.html` | 15 分鐘 |
| 人工核准點 | `labs/human-approval-gates.html` | 12 分鐘 |
| 成本×速度×品質 | `labs/cost-speed-quality.html` | 12 分鐘 |

## AI 脈絡時間軸（51 個節點，與 lab 分開計算）

入口：`papers.html`（頂部隨機三個問題＋四階段曲線＋六時代時間軸，最新在最上面）；每節點一頁在 `papers/<slug>.html`，問題式標題，論文只是路標。
四塊：那時候卡在哪／關鍵一步（含生活比喻）／世界變了什麼／動手玩（連既有 lab）。
定位是大眾科普問題驅動，不是學術站：先回答為什麼 ChatGPT 厲害、Nano Banana 改圖強、何時開始談 AI 代理；故事先行、白話零公式、圖為自製 SVG 示意，
原文／官方來源連結放在每篇頁尾小字。含兩篇批判線與多個產品／現象／能力節點，及 1950 年代起的源頭節點。

### 源頭（1950–1999）

- 1956 「AI」這個詞，是誰在什麼時候取的？（`papers/dartmouth-1956.html`）：1956 年夏天，幾位學者在達特茅斯開了兩個月的會，替這個新領域取了名：Artificial Intelligence。
- 1957 第一個想「什麼問題都能解」的程式，長什麼樣？（`papers/general-problem-solver.html`）：GPS 不專解某一種題：給它目標與現況的差距，它就自己找能縮小差距的步驟。
- 1974 AI 為什麼兩度被打入冷宮？（`papers/ai-winter.html`）：承諾開太滿、成果跟不上，經費就被抽走——AI 史上發生過兩次，整整凍了十幾年。
- 1997 機器下贏西洋棋王，靠的是智慧還是蠻力？（`papers/deep-blue.html`）：Deep Blue 以 3.5 比 2.5 擊敗世界冠軍 Kasparov，靠的是專用晶片的海量搜尋，不是學習。

### 醞釀（2000–2011）

- 2001 為什麼一群笨樹投票，反而更準？（`papers/random-forests.html`）：很多棵各自有點隨機的決策樹一起投票，往往比一棵精心調好的樹更穩。
- 2003 詞為什麼要有「位置」？（`papers/neural-language-model.html`）：讓每個詞變成一串數字座標，意思相近的詞自然靠在一起，模型才學得會沒見過的句子。
- 2006 深網路為什麼以前練不動？（`papers/reducing-dimensionality-2006.html`）：先一層一層預訓練，再整體微調，深層神經網路終於練得起來。
- 2009 為什麼先蓋題庫，比發明模型重要？（`papers/imagenet.html`）：沒有新模型，先花大力氣蒐集並標好上百萬張圖片——資料本身就是貢獻。
- 2000 AI 到底怎麼學？五種學法一次看懂（`papers/how-ai-learns.html`）：有答案可對照、沒答案自己找規律、邊做邊被獎懲、看示範學——AI 的學法就這幾大類。

### 爆發（2012–2016）

- 2012 2012 年，機器看圖為什麼突然大躍進？（`papers/alexnet.html`）：大資料＋GPU＋深卷積網路，在影像競賽把錯誤率一次壓低一大截。
- 2013 詞義為什麼能變成方向？（`papers/word2vec.html`）：用簡單快速的方法把詞變成向量，意思的關係變成空間裡的方向。
- 2014 造假者和鑑定師對練，會發生什麼事？（`papers/gan.html`）：一個網路負責造假、一個負責抓假，互相逼對方變強。
- 2014 翻譯時，機器為什麼要回頭看？（`papers/attention-bahdanau.html`）：翻譯每個詞時，讓模型自己決定要回頭看原文的哪幾個詞。
- 2015 網路越深為什麼反而越差？給它一條捷徑呢？（`papers/resnet.html`）：每層只學「要改多少」，原來的訊號走捷徑直達，深到上百層也練得動。
- 2016 機器為什麼下得贏圍棋高手？（`papers/alphago.html`）：深網路學棋感、搜尋算後續，合起來擊敗職業棋手。
- 2013 把圖片壓成一團機率，再抽樣生新圖？（`papers/vae.html`）：VAE 把每張圖壓成「一小團可能的位置」，從那團裡抽樣，就能生出沒見過的新圖。
- 2015 機器看圖，分三種任務：是什麼、在哪、邊界在哪？（`papers/perception-ai.html`）：圖像分類回答「這是什麼」，物件偵測回答「在哪」，圖像分割回答「邊界到哪」——Perception AI 的三件基本功。

### 語言（2017–2020）

- 2017 為什麼機器突然讀得懂長文章？（`papers/transformer.html`）：拿掉循序處理，整句話同時互相對焦，訓練快得多、也放大得起來。
- 2018 先讀遍天下，再學專長——為什麼有效？（`papers/bert.html`）：先用遮字填空讓模型讀大量文字打底，再針對任務微調，一招通吃很多語言任務。
- 2018 為什麼人臉辨識對某些人不公平？（`papers/gender-shades.html`）：商用性別分類系統對深膚色女性的錯誤率，遠高於淺膚色男性——平均準確率把這件事藏起來了。
- 2020 模型變大，變強多少能先算出來嗎？（`papers/scaling-laws.html`）：模型、資料、算力變大時，語言模型的表現以可預測的規律變好。
- 2020 給幾個例子，AI 為什麼就會做新任務？（`papers/gpt3.html`）：模型大到一個程度後，只要在 prompt 裡給幾個例子，它就能做沒專門訓練過的任務。
- 2020 從一團噪點，怎麼洗出一張圖？（`papers/ddpm.html`）：先學會一步步把圖弄糊，再反過來一步步去噪，噪點就能洗成一張圖。
- 2017 不看人類棋譜，機器能自己學會下棋嗎？（`papers/alphazero.html`）：AlphaZero 只給規則、完全自我對弈，幾小時就超越 AlphaGo，還順便攻下西洋棋與將棋。
- 2018 GPT 的第一代，長什麼樣？（`papers/gpt1.html`）：GPT-1 證明了配方：先用生成式預訓練讀大量文字，再微調做任務——後來的 GPT 全是這條線放大。

### 大眾（2021–2022）

- 2021 圖和文為什麼能放進同一個座標系？（`papers/clip.html`）：用網路上圖文成對的資料訓練，讓圖片和文字落進同一個座標系。
- 2021 蛋白質的形狀，為什麼 AI 猜得出來？（`papers/alphafold2.html`）：給蛋白質的胺基酸序列，模型預測出它的三維形狀，準到接近實驗量測。
- 2021 會說話，為什麼不等於懂？（`papers/stochastic-parrots.html`）：大型語言模型像鸚鵡學舌：拼湊看過的語言形式，卻沒有在指涉任何意義——而代價由誰付，要算清楚。
- 2022 AI 很會接話，為什麼還要教它聽人話？（`papers/instructgpt.html`）：用人類對回答的排序來微調模型，模型變得更聽指令、更少胡言亂語。
- 2022 文字生圖為什麼突然跑得起、玩得起？（`papers/latent-diffusion.html`）：先把圖壓縮到小得多的潛在空間再做擴散，文字生圖便宜到一般人跑得起。
- 2022 AI 什麼時候開始講全世界的語言？（`papers/when-multilingual.html`）：2022 年一個模型就能在 200 種語言之間直接翻譯；同年底 ChatGPT 讓中文使用者直接開口問。
- 2022 AI 什麼時候開始聽得懂人話？（`papers/when-ai-listening.html`）：2022 年 Whisper 用 68 萬小時網路語音練出耐吵、耐口音的耳朵，語音轉文字變成免費工具。
- 2022 為什麼 ChatGPT 讓大家覺得這麼厲害？（`papers/why-chatgpt.html`）：不是單一發明：大模型規模＋指令微調＋聊天介面，把能力變成人人打開就能用。
- 2022 為什麼 AI 畫圖突然爆紅？（`papers/why-ai-art-boom.html`）：打一句話就生圖、模型又能下載回家跑，畫圖第一次變成人人能玩的即時玩具。
- 2021 AI 什麼時候開始會寫程式？（`papers/when-ai-coding.html`）：2021 年起，AI 坐在編輯器裡幫你補完下一行、甚至整個函式——寫程式從打字變成審稿。

### 開源、代理與算帳（2023–）

- 2023 權重公開之後，發生了什麼事？（`papers/llama.html`）：用公開資料訓練、把權重釋出給研究社群，中小模型也能打得有聲有色。
- 2023 語言模型為什麼能看圖說話？（`papers/llava.html`）：把視覺編碼器接到語言模型上，用合成的看圖問答資料教它看圖聊天。
- 2023 教 AI 偏好好回答，為什麼不用繞遠路？（`papers/dpo.html`）：直接用「哪個回答比較好」的配對資料微調模型，跳過獎勵模型與強化學習的複雜流程。
- 2023 為什麼 AI 會一本正經胡說八道？（`papers/why-hallucination.html`）：它被訓練成「接出最像樣的下一句」，不是「說出查證過的事實」，流利和正確是兩回事。
- 2023 為什麼開源模型追這麼快？（`papers/why-open-source-fast.html`）：權重一公開，全球社群同時接力改良；加上對齊方法變便宜，差距以月為單位縮小。
- 2023 什麼時候大家開始談 AI 代理？（`papers/when-ai-agents.html`）：2023 年春天 AutoGPT 帶起話題但多半是玩具；工具呼叫與 MCP 標準化後，代理才慢慢變實用。
- 2024 AI 什麼時候開始一次讀完整本書？（`papers/when-long-context.html`）：2024 年模型一次能讀進約 70 萬個英文單字——整本書、整個程式專案、一小時影片一起問。
- 2024 AI 什麼時候開始會拍影片？（`papers/when-ai-video.html`）：2024 年打一句話，AI 就能生出長達一分鐘、鏡頭會動的影片——拍片門檻第一次掉到打字。
- 2024 AI 什麼時候小到能跑進手機？（`papers/when-edge-ai.html`）：2024 年 38 億參數的小模型能在手機上離線跑，AI 從雲端機房搬進口袋與邊緣裝置。
- 2024 AI 什麼時候學會想久一點再回答？（`papers/when-reasoning.html`）：2024 年 o1 學會先在心裡打草稿、檢查、換方法再回答，數學競賽答對率從約一成跳到七成多。
- 2024 AI 什麼時候開始能操作我們的電腦？（`papers/when-computer-use.html`）：2024 年 10 月起，AI 開始像人一樣看螢幕、動滑鼠、打鍵盤——不用專用接口，靠像素操作。
- 2025 AI 什麼時候開始會自己做研究？（`papers/when-deep-research.html`）：2025 年起，給 AI 一個問題，它自己上網查幾百個來源、花 5 到 30 分鐘寫成附引用的報告。
- 2025 AI 什麼時候開始在腦中模擬整個世界？（`papers/when-world-model.html`）：從預測下一個字，走向預測「我往前走，世界會變怎樣」——2025 年已能即時生成可走動的世界，但還在路上。
- 2025 為什麼 Google Nano Banana 改圖這麼厲害？（`papers/why-nano-banana.html`）：生圖和改圖長在同一個多模態模型裡：聽得懂指令、記得住人物長相、能一輪一輪接著改。
- 2023 AI 生成的圖，怎麼標記、怎麼驗證？（`papers/ai-watermark.html`）：浮水印把「這是 AI 生成的」訊號藏進像素／聲音／文字裡，人眼看不出，偵測器讀得到。
- 2026 只看筆桿傾斜，AI 能猜出你在寫什麼字？（`papers/sota-astra-pen.html`）：把紙與筆尖遮住、只拍手與筆桿，最新多模態模型能從傾斜軌跡與摩擦聲反推寫了什麼——多數是社群示範，未經獨立實驗室驗證。

## 每個 lab 的共同規格

- 至少 2 個真控制項（滑桿／選單／按鈕／輸入／勾選），調整即時改變畫面與量化回饋。
- 學習目標一句、要打破的誤解、教師提問一句、建議時間。
- 可複製 AI prompt（點名該頁真實控制項名稱與範圍）與複製按鈕。
- 回首頁連結與結尾收束句。
- 手機寬度可操作（responsive）。
