# CAVEDU AI Literacy Playground

看懂 AI、查證 AI、安全地用 AI。對象：國中以上學生、教師、一般成人。

本站回答的問題：AI 怎麼學、怎麼生成、怎麼判斷它對不對、怎麼安全地用？
不訓練真模型、不需帳號、不需 API Key、無外部 CDN，純 HTML/CSS/JS，離線可跑。

四站互連：[STEAM](https://cavedunissin.github.io/cavedu-steam-playground/)、[Physical AI](https://cavedunissin.github.io/cavedu-physical-ai-playground/)、[Maker（姊妹站）](https://cavedunissin.github.io/cavedu-maker-playground/)。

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

首頁 lab 數字由 lab 清單資料（JS array）自動計算，不手寫；清單裡每一格都可玩。

## Lab 清單（36 個）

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

### F. 用 AI 做事（工作流與 Agent，6 個）

| Lab | slug | 建議時間 |
|---|---|---|
| 任務拆解 | `labs/task-decomposition.html` | 15 分鐘 |
| 給 AI 的規格與驗收 | `labs/spec-acceptance.html` | 12 分鐘 |
| 工具選擇 | `labs/tool-selection.html` | 12 分鐘 |
| Agent 迴圈 | `labs/agent-loop.html` | 15 分鐘 |
| 人工核准點 | `labs/human-approval-gates.html` | 12 分鐘 |
| 成本×速度×品質 | `labs/cost-speed-quality.html` | 12 分鐘 |

## 每個 lab 的共同規格

- 至少 2 個真控制項（滑桿／選單／按鈕／輸入／勾選），調整即時改變畫面與量化回饋。
- 學習目標一句、要打破的誤解、教師提問一句、建議時間。
- 可複製 AI prompt（點名該頁真實控制項名稱與範圍）與複製按鈕。
- 回首頁連結與結尾收束句。
- 手機寬度可操作（responsive）。
