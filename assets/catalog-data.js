/* CAVEDU AI Literacy Playground — 44 Lab Citations, Curriculum Mapping & Timeline Links (SSOT) */
window.CAVEDU_CATALOG = {
  version: "2027-01",
  siteUrl: "https://cavedunissin.github.io/cavedu-ai-literacy-playground/",
  labs: {
    "training-data-bias": {
      idx: "LAB 01", cat: "A", grades: ["jh", "sh"], unesco: "AI 倫理", moe: "資訊科技・資料偏誤與公平",
      papers: ["gender-shades", "imagenet"],
      citations: [
        { authors: "Buolamwini, J., & Gebru, T.", year: 2018, title: "Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification", venue: "FAT* / PMLR 81", url: "https://proceedings.mlr.press/v81/buolamwini18a.html", key: "buolamwini2018gender" },
        { authors: "Mehrabi, N., Morstatter, F., Saxena, N., Lerman, K., & Galstyan, A.", year: 2021, title: "A Survey on Bias and Fairness in Machine Learning", venue: "ACM Computing Surveys", url: "https://doi.org/10.1145/3457607", key: "mehrabi2021survey" }
      ]
    },
    "draw-decision-boundary": {
      idx: "LAB 02", cat: "A", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・監督式分類模型",
      papers: ["random-forests", "how-ai-learns"],
      citations: [
        { authors: "Cortes, C., & Vapnik, V.", year: 1995, title: "Support-Vector Networks", venue: "Machine Learning 20(3)", url: "https://doi.org/10.1007/BF00994018", key: "cortes1995svm" },
        { authors: "Rosenblatt, F.", year: 1958, title: "The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain", venue: "Psychological Review", url: "https://doi.org/10.1037/h0042519", key: "rosenblatt1958perceptron" }
      ]
    },
    "overfitting": {
      idx: "LAB 03", cat: "A", grades: ["jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・模型訓練與泛化",
      papers: ["resnet", "how-ai-learns"],
      citations: [
        { authors: "Geman, S., Bienenstock, E., & Doursat, R.", year: 1992, title: "Neural Networks and the Bias/Variance Dilemma", venue: "Neural Computation 4(1)", url: "https://doi.org/10.1162/neco.1992.4.1.1", key: "geman1992bias" },
        { authors: "Belkin, M., Hsu, D., Ma, S., & Mandal, S.", year: 2019, title: "Reconciling Modern Machine-Learning Practice and the Classical Bias–Variance Trade-Off", venue: "PNAS", url: "https://doi.org/10.1073/pnas.1903070116", key: "belkin2019reconciling" }
      ]
    },
    "feature-selection": {
      idx: "LAB 04", cat: "A", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・資料特徵與表示法",
      papers: ["reducing-dimensionality-2006", "random-forests"],
      citations: [
        { authors: "Guyon, I., & Elisseeff, A.", year: 2003, title: "An Introduction to Variable and Feature Selection", venue: "JMLR 3, 1157–1182", url: "https://www.jmlr.org/papers/v3/guyon03a.html", key: "guyon2003feature" },
        { authors: "Hinton, G. E., & Salakhutdinov, R. R.", year: 2006, title: "Reducing the Dimensionality of Data with Neural Networks", venue: "Science", url: "https://doi.org/10.1126/science.1127647", key: "hinton2006reducing" }
      ]
    },
    "label-noise": {
      idx: "LAB 05", cat: "A", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・資料品質與標註",
      papers: ["imagenet", "how-ai-learns"],
      citations: [
        { authors: "Northcutt, C. G., Athalye, A., & Mueller, J.", year: 2021, title: "Pervasive Label Errors in Test Sets Destabilize Machine Learning Benchmarks", venue: "NeurIPS Datasets & Benchmarks", url: "https://arxiv.org/abs/2103.14749", key: "northcutt2021label" },
        { authors: "Zhang, C., Bengio, S., Hardt, M., Recht, B., & Vinyals, O.", year: 2017, title: "Understanding Deep Learning Requires Rethinking Generalization", venue: "ICLR 2017", url: "https://arxiv.org/abs/1611.03530", key: "zhang2017understanding" }
      ]
    },
    "data-leakage": {
      idx: "LAB 06", cat: "A", grades: ["jh", "sh"], unesco: "AI 系統設計", moe: "資訊科技・科學驗證與重現性",
      papers: ["alphafold2", "imagenet"],
      citations: [
        { authors: "Kaufman, S., Rosset, S., Perlich, C., & Stitelman, O.", year: 2012, title: "Leakage in Data Mining: Formulation, Detection, and Avoidance", venue: "ACM TKDD 6(4)", url: "https://doi.org/10.1145/2382577.2382579", key: "kaufman2012leakage" },
        { authors: "Kapoor, S., & Narayanan, A.", year: 2023, title: "Leakage and the Reproducibility Crisis in Machine-Learning-Based Science", venue: "Patterns", url: "https://doi.org/10.1016/j.patter.2023.100804", key: "kapoor2023leakage" }
      ]
    },
    "next-token-prediction": {
      idx: "LAB 07", cat: "B", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・機率語言模型原理",
      papers: ["neural-language-model", "transformer", "gpt1"],
      citations: [
        { authors: "Shannon, C. E.", year: 1951, title: "Prediction and Entropy of Printed English", venue: "Bell System Technical Journal 30(1)", url: "https://doi.org/10.1002/j.1538-7305.1951.tb01366.x", key: "shannon1951prediction" },
        { authors: "Bengio, Y., Ducharme, R., Vincent, P., & Janvin, C.", year: 2003, title: "A Neural Probabilistic Language Model", venue: "JMLR 3", url: "https://www.jmlr.org/papers/v3/bengio03a.html", key: "bengio2003neural" }
      ]
    },
    "temperature-sampling": {
      idx: "LAB 08", cat: "B", grades: ["jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・生成式參數與機率抽樣",
      papers: ["gpt3", "why-chatgpt"],
      citations: [
        { authors: "Holtzman, A., Buys, J., Du, L., Forbes, M., & Choi, Y.", year: 2020, title: "The Curious Case of Neural Text Degeneration", venue: "ICLR 2020", url: "https://arxiv.org/abs/1904.09751", key: "holtzman2020curious" },
        { authors: "Ackley, D. H., Hinton, G. E., & Sejnowski, T. J.", year: 1985, title: "A Learning Algorithm for Boltzmann Machines", venue: "Cognitive Science", url: "https://doi.org/10.1207/s15516709cog0901_7", key: "ackley1985boltzmann" }
      ]
    },
    "token-cost": {
      idx: "LAB 09", cat: "B", grades: ["jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・文字編碼與運算成本",
      papers: ["when-multilingual", "word2vec", "llama"],
      citations: [
        { authors: "Sennrich, R., Haddow, B., & Birch, A.", year: 2016, title: "Neural Machine Translation of Rare Words with Subword Units", venue: "ACL 2016", url: "https://doi.org/10.18653/v1/P16-1162", key: "sennrich2016bpe" },
        { authors: "Petrov, A., La Malfa, E., Torr, P. H. S., & Bibi, A.", year: 2023, title: "Language Model Tokenizers Introduce Unfairness Between Languages", venue: "NeurIPS 2023", url: "https://arxiv.org/abs/2305.15425", key: "petrov2023tokenizers" }
      ]
    },
    "context-window": {
      idx: "LAB 10", cat: "B", grades: ["jh", "sh"], unesco: "AI 系統設計", moe: "資訊科技・上下文管理與記憶限制",
      papers: ["transformer", "when-long-context", "attention-bahdanau"],
      citations: [
        { authors: "Vaswani, A., et al.", year: 2017, title: "Attention Is All You Need", venue: "NeurIPS 2017", url: "https://arxiv.org/abs/1706.03762", key: "vaswani2017attention" },
        { authors: "Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P.", year: 2024, title: "Lost in the Middle: How Language Models Use Long Contexts", venue: "TACL 12", url: "https://doi.org/10.1162/tacl_a_00638", key: "liu2024lost" }
      ]
    },
    "prompt-specificity": {
      idx: "LAB 11", cat: "B", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "數位教學指引・提示詞設計素養",
      papers: ["gpt3", "instructgpt", "why-chatgpt"],
      citations: [
        { authors: "Brown, T., et al.", year: 2020, title: "Language Models are Few-Shot Learners", venue: "NeurIPS 2020", url: "https://arxiv.org/abs/2005.14165", key: "brown2020fewshot" },
        { authors: "Ouyang, L., et al.", year: 2022, title: "Training Language Models to Follow Instructions with Human Feedback", venue: "NeurIPS 2022", url: "https://arxiv.org/abs/2203.02155", key: "ouyang2022instructgpt" }
      ]
    },
    "hallucination-check": {
      idx: "LAB 12", cat: "B", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數位教學指引・事實查證與證據推論",
      papers: ["why-hallucination", "stochastic-parrots"],
      citations: [
        { authors: "Ji, Z., et al.", year: 2023, title: "Survey of Hallucination in Natural Language Generation", venue: "ACM Computing Surveys 55(12)", url: "https://doi.org/10.1145/3571730", key: "ji2023hallucination" },
        { authors: "Thorne, J., Vlachos, A., Christodoulopoulos, C., & Mittal, A.", year: 2018, title: "FEVER: A Large-Scale Dataset for Fact Extraction and VERification", venue: "NAACL 2018", url: "https://doi.org/10.18653/v1/N18-1074", key: "thorne2018fever" }
      ]
    },
    "resolution-recognition": {
      idx: "LAB 13", cat: "C", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・影像品質與強健性",
      papers: ["alexnet", "perception-ai", "llava"],
      citations: [
        { authors: "Dodge, S., & Karam, L.", year: 2016, title: "Understanding How Image Quality Affects Deep Neural Networks", venue: "QoMEX 2016", url: "https://arxiv.org/abs/1604.04004", key: "dodge2016image" },
        { authors: "Hendrycks, D., & Dietterich, T.", year: 2019, title: "Benchmarking Neural Network Robustness to Common Corruptions and Perturbations", venue: "ICLR 2019", url: "https://arxiv.org/abs/1903.12261", key: "hendrycks2019robustness" }
      ]
    },
    "precision-recall-threshold": {
      idx: "LAB 14", cat: "C", grades: ["sh"], unesco: "AI 系統設計", moe: "數學／資訊・分類評估指標取捨",
      papers: ["perception-ai", "gender-shades"],
      citations: [
        { authors: "Fawcett, T.", year: 2006, title: "An Introduction to ROC Analysis", venue: "Pattern Recognition Letters 27(8)", url: "https://doi.org/10.1016/j.patrec.2005.10.010", key: "fawcett2006roc" },
        { authors: "Saito, T., & Rehmsmeier, M.", year: 2015, title: "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets", venue: "PLOS ONE", url: "https://doi.org/10.1371/journal.pone.0118432", key: "saito2015precision" }
      ]
    },
    "speech-noise": {
      idx: "LAB 15", cat: "C", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・語音訊號與抗噪辨識",
      papers: ["when-ai-listening"],
      citations: [
        { authors: "Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I.", year: 2023, title: "Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)", venue: "ICML 2023", url: "https://arxiv.org/abs/2212.04356", key: "radford2023whisper" }
      ]
    },
    "ocr-degradation": {
      idx: "LAB 16", cat: "C", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・光學字元辨識與卷積網路",
      papers: ["llava", "alexnet"],
      citations: [
        { authors: "LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P.", year: 1998, title: "Gradient-Based Learning Applied to Document Recognition", venue: "Proceedings of the IEEE 86(11)", url: "https://doi.org/10.1109/5.726791", key: "lecun1998lenet" }
      ]
    },
    "deepfake-verification": {
      idx: "LAB 17", cat: "C", grades: ["jh", "sh"], unesco: "AI 倫理", moe: "媒體識讀・深偽影音與來源查證",
      papers: ["ai-watermark", "gan", "when-ai-video", "why-nano-banana"],
      citations: [
        { authors: "Chesney, R., & Citron, D. K.", year: 2019, title: "Deep Fakes: A Looming Challenge for Privacy, Democracy, and National Security", venue: "California Law Review 107", url: "https://doi.org/10.15779/Z38RV0D15J", key: "chesney2019deepfakes" },
        { authors: "C2PA Coalition", year: 2024, title: "Content Credentials Technical Specification v2.1", venue: "Coalition for Content Provenance and Authenticity", url: "https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html", key: "c2pa2024spec" }
      ]
    },
    "recommender-bubble": {
      idx: "LAB 18", cat: "C", grades: ["el", "jh", "sh"], unesco: "AI 倫理", moe: "媒體識讀・推薦演算法與同溫層",
      papers: ["perception-ai", "clip"],
      citations: [
        { authors: "Bakshy, E., Messing, S., & Adamic, L. A.", year: 2015, title: "Exposure to Ideologically Diverse News and Opinion on Facebook", venue: "Science 348(6239)", url: "https://doi.org/10.1126/science.aaa1160", key: "bakshy2015exposure" },
        { authors: "Covington, P., Adams, J., & Sargin, E.", year: 2016, title: "Deep Neural Networks for YouTube Recommendations", venue: "ACM RecSys 2016", url: "https://doi.org/10.1145/2959100.2959190", key: "covington2016youtube" }
      ]
    },
    "headline-spin": {
      idx: "LAB 19", cat: "D", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "媒體識讀・情緒誘餌與假訊息傳播",
      papers: ["why-hallucination", "stochastic-parrots"],
      citations: [
        { authors: "Vosoughi, S., Roy, D., & Aral, S.", year: 2018, title: "The Spread of True and False News Online", venue: "Science 359(6380), 1146–1151", url: "https://doi.org/10.1126/science.aap9559", key: "vosoughi2018spread" },
        { authors: "Loewenstein, G.", year: 1994, title: "The Psychology of Curiosity: A Review and Reinterpretation", venue: "Psychological Bulletin", url: "https://doi.org/10.1037/0033-2909.116.1.75", key: "loewenstein1994curiosity" }
      ]
    },
    "chart-deception": {
      idx: "LAB 20", cat: "D", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數學素養・統計圖表誤導辨識",
      papers: ["why-hallucination"],
      citations: [
        { authors: "Pandey, A. V., Rall, K., Satterthwaite, M. L., Nov, O., & Bertini, E.", year: 2015, title: "How Deceptive Are Deceptive Visualizations?: An Empirical Analysis of Common Distortion Techniques", venue: "ACM CHI 2015", url: "https://doi.org/10.1145/2702123.2702608", key: "pandey2015deceptive" }
      ]
    },
    "correlation-causation": {
      idx: "LAB 21", cat: "D", grades: ["jh", "sh"], unesco: "以人為本思維", moe: "數學與自然・相關性與因果推論",
      papers: ["how-ai-learns"],
      citations: [
        { authors: "Pearl, J.", year: 2009, title: "Causal Inference in Statistics: An Overview", venue: "Statistics Surveys 3", url: "https://doi.org/10.1214/09-SS057", key: "pearl2009causal" }
      ]
    },
    "bayes-base-rate": {
      idx: "LAB 22", cat: "D", grades: ["sh"], unesco: "AI 技術與應用", moe: "數學・條件機率與貝氏定理",
      papers: ["how-ai-learns"],
      citations: [
        { authors: "Gigerenzer, G., & Hoffrage, U.", year: 1995, title: "How to Improve Bayesian Reasoning Without Instruction: Frequency Formats", venue: "Psychological Review 102(4)", url: "https://doi.org/10.1037/0033-295X.102.4.684", key: "gigerenzer1995bayesian" },
        { authors: "Tversky, A., & Kahneman, D.", year: 1974, title: "Judgment under Uncertainty: Heuristics and Biases", venue: "Science", url: "https://doi.org/10.1126/science.185.4157.1124", key: "tversky1974judgment" }
      ]
    },
    "search-ranking": {
      idx: "LAB 23", cat: "D", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・檢索排序與資訊識讀",
      papers: ["bert", "when-deep-research", "clip"],
      citations: [
        { authors: "Brin, S., & Page, L.", year: 1998, title: "The Anatomy of a Large-Scale Hypertextual Web Search Engine", venue: "Computer Networks and ISDN Systems 30", url: "https://doi.org/10.1016/S0169-7552(98)00110-X", key: "brin1998pagerank" },
        { authors: "Joachims, T., Swaminathan, A., & Schnabel, T.", year: 2017, title: "Unbiased Learning-to-Rank with Biased Feedback", venue: "ACM WSDM 2017", url: "https://doi.org/10.1145/3018661.3018699", key: "joachims2017unbiased" }
      ]
    },
    "mean-median": {
      idx: "LAB 24", cat: "D", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數學素養・集中趨勢與極端值",
      papers: ["gender-shades"],
      citations: [
        { authors: "Huber, P. J.", year: 1964, title: "Robust Estimation of a Location Parameter", venue: "Annals of Mathematical Statistics", url: "https://doi.org/10.1214/aoms/1177703732", key: "huber1964robust" }
      ]
    },
    "quasi-identifier": {
      idx: "LAB 25", cat: "E", grades: ["jh", "sh"], unesco: "AI 倫理", moe: "資訊安全・個資保護與 k-匿名化",
      papers: ["sota-astra-pen"],
      citations: [
        { authors: "Sweeney, L.", year: 2002, title: "k-Anonymity: A Model for Protecting Privacy", venue: "IJUFKS 10(5)", url: "https://doi.org/10.1142/S0218488502001648", key: "sweeney2002kanonymity" },
        { authors: "Narayanan, A., & Shmatikov, V.", year: 2008, title: "Robust De-anonymization of Large Sparse Datasets", venue: "IEEE S&P 2008", url: "https://doi.org/10.1109/SP.2008.33", key: "narayanan2008deanonymization" }
      ]
    },
    "fairness-metrics": {
      idx: "LAB 26", cat: "E", grades: ["sh"], unesco: "AI 倫理", moe: "公民與資訊・演算法公平取捨",
      papers: ["gender-shades"],
      citations: [
        { authors: "Kleinberg, J., Mullainathan, S., & Raghavan, M.", year: 2017, title: "Inherent Trade-Offs in the Fair Determination of Risk Scores", venue: "ITCS 2017", url: "https://arxiv.org/abs/1609.05807", key: "kleinberg2017inherent" },
        { authors: "Chouldechova, A.", year: 2017, title: "Fair Prediction with Disparate Impact: A Study of Bias in Recidivism Prediction Instruments", venue: "Big Data 5(2)", url: "https://doi.org/10.1089/big.2016.0047", key: "chouldechova2017fair" }
      ]
    },
    "face-recognition-threshold": {
      idx: "LAB 27", cat: "E", grades: ["jh", "sh"], unesco: "AI 倫理", moe: "資訊科技・生物辨識誤認與人權",
      papers: ["gender-shades", "perception-ai"],
      citations: [
        { authors: "Grother, P., Ngan, M., & Hanaoka, K.", year: 2019, title: "Face Recognition Vendor Test (FRVT) Part 3: Demographic Effects", venue: "NIST IR 8280", url: "https://doi.org/10.6028/NIST.IR.8280", key: "grother2019frvt" },
        { authors: "Buolamwini, J., & Gebru, T.", year: 2018, title: "Gender Shades: Intersectional Accuracy Disparities in Commercial Gender Classification", venue: "FAT* / PMLR 81", url: "https://proceedings.mlr.press/v81/buolamwini18a.html", key: "buolamwini2018gender" }
      ]
    },
    "copyright-citation": {
      idx: "LAB 28", cat: "E", grades: ["el", "jh", "sh"], unesco: "AI 倫理", moe: "數位教學指引・著作權與 AI 引用揭露",
      papers: ["why-ai-art-boom", "latent-diffusion", "ai-watermark"],
      citations: [
        { authors: "Henderson, P., Li, X., Jurafsky, D., Hashimoto, T., Lemley, M. A., & Liang, P.", year: 2023, title: "Foundation Models and Fair Use", venue: "arXiv:2303.15715", url: "https://arxiv.org/abs/2303.15715", key: "henderson2023fairuse" },
        { authors: "Carlini, N., et al.", year: 2023, title: "Extracting Training Data from Diffusion Models", venue: "USENIX Security 2023", url: "https://arxiv.org/abs/2301.13188", key: "carlini2023extracting" }
      ]
    },
    "academic-integrity": {
      idx: "LAB 29", cat: "E", grades: ["el", "jh", "sh"], unesco: "AI 倫理", moe: "數位教學指引・學術誠信與合理揭露",
      papers: ["why-chatgpt", "why-hallucination"],
      citations: [
        { authors: "UNESCO", year: 2023, title: "Guidance for Generative AI in Education and Research", venue: "UNESCO", url: "https://unesdoc.unesco.org/ark:/48223/pf0000386693", key: "unesco2023genai" },
        { authors: "Kasneci, E., et al.", year: 2023, title: "ChatGPT for Good? On Opportunities and Challenges of Large Language Models for Education", venue: "Learning and Individual Differences", url: "https://doi.org/10.1016/j.lindif.2023.102274", key: "kasneci2023chatgpt" }
      ]
    },
    "phishing-red-flags": {
      idx: "LAB 30", cat: "E", grades: ["el", "jh", "sh"], unesco: "AI 倫理", moe: "資安與防詐・社交工程與 AI 釣魚",
      papers: ["ai-watermark", "why-hallucination"],
      citations: [
        { authors: "Hazell, J.", year: 2023, title: "Spear Phishing With Large Language Models", venue: "arXiv:2305.06972", url: "https://arxiv.org/abs/2305.06972", key: "hazell2023spear" },
        { authors: "Ferreira, A., Coventry, L., & Lenzini, G.", year: 2015, title: "Principles of Persuasion in Social Engineering and Their Use in Phishing", venue: "IFIP SEC 2015", url: "https://doi.org/10.1007/978-3-319-18467-8_3", key: "ferreira2015persuasion" }
      ]
    },
    "task-decomposition": {
      idx: "LAB 31", cat: "F", grades: ["el", "jh", "sh"], unesco: "AI 系統設計", moe: "運算思維・問題拆解與相依圖",
      papers: ["general-problem-solver", "when-reasoning", "alphazero"],
      citations: [
        { authors: "Wei, J., et al.", year: 2022, title: "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models", venue: "NeurIPS 2022", url: "https://arxiv.org/abs/2201.11903", key: "wei2022cot" },
        { authors: "Khot, T., et al.", year: 2023, title: "Decomposed Prompting: A Modular Approach for Solving Complex Tasks", venue: "ICLR 2023", url: "https://arxiv.org/abs/2210.02406", key: "khot2023decomposed" }
      ]
    },
    "spec-acceptance": {
      idx: "LAB 32", cat: "F", grades: ["jh", "sh"], unesco: "AI 系統設計", moe: "運算思維・規格定義與驗收測試",
      papers: ["when-ai-coding", "dpo", "ai-winter"],
      citations: [
        { authors: "Chen, M., et al.", year: 2021, title: "Evaluating Large Language Models Trained on Code", venue: "arXiv:2107.03374", key: "chen2021codex", url: "https://arxiv.org/abs/2107.03374" }
      ]
    },
    "tool-selection": {
      idx: "LAB 33", cat: "F", grades: ["el", "jh", "sh"], unesco: "AI 系統設計", moe: "資訊科技・人機協作與工具調用",
      papers: ["when-ai-agents", "alphago"],
      citations: [
        { authors: "Schick, T., et al.", year: 2023, title: "Toolformer: Language Models Can Teach Themselves to Use Tools", venue: "NeurIPS 2023", url: "https://arxiv.org/abs/2302.04761", key: "schick2023toolformer" },
        { authors: "Patil, S. G., Zhang, T., Wang, X., & Gonzalez, J. E.", year: 2024, title: "Gorilla: Large Language Model Connected with Massive APIs", venue: "NeurIPS 2024", url: "https://arxiv.org/abs/2305.15334", key: "patil2024gorilla" }
      ]
    },
    "agent-loop": {
      idx: "LAB 34", cat: "F", grades: ["jh", "sh"], unesco: "AI 系統設計", moe: "資訊科技・AI 代理推理與驗證迴圈",
      papers: ["when-ai-agents", "when-computer-use", "when-deep-research"],
      citations: [
        { authors: "Yao, S., et al.", year: 2023, title: "ReAct: Synergizing Reasoning and Acting in Language Models", venue: "ICLR 2023", url: "https://arxiv.org/abs/2210.03629", key: "yao2023react" },
        { authors: "Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K., & Yao, S.", year: 2023, title: "Reflexion: Language Agents with Verbal Reinforcement Learning", venue: "NeurIPS 2023", url: "https://arxiv.org/abs/2303.11366", key: "shinn2023reflexion" }
      ]
    },
    "human-approval-gates": {
      idx: "LAB 35", cat: "F", grades: ["jh", "sh"], unesco: "以人為本思維", moe: "AI 治理・人類監督與風險分級",
      papers: ["when-computer-use", "when-ai-agents", "instructgpt"],
      citations: [
        { authors: "Amodei, D., et al.", year: 2016, title: "Concrete Problems in AI Safety", venue: "arXiv:1606.06565", url: "https://arxiv.org/abs/1606.06565", key: "amodei2016safety" },
        { authors: "Parasuraman, R., Sheridan, T. B., & Wickens, C. D.", year: 2000, title: "A Model for Types and Levels of Human Interaction with Automation", venue: "IEEE Trans. SMC", url: "https://doi.org/10.1109/3468.844354", key: "parasuraman2000automation" }
      ]
    },
    "cost-speed-quality": {
      idx: "LAB 36", cat: "F", grades: ["jh", "sh"], unesco: "AI 系統設計", moe: "資訊科技・系統效能與資源配置",
      papers: ["scaling-laws", "when-edge-ai", "why-open-source-fast"],
      citations: [
        { authors: "Chen, L., Zaharia, M., & Zou, J.", year: 2023, title: "FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance", venue: "TMLR / arXiv:2305.05176", url: "https://arxiv.org/abs/2305.05176", key: "chen2023frugalgpt" },
        { authors: "Hoffmann, J., et al.", year: 2022, title: "Training Compute-Optimal Large Language Models (Chinchilla)", venue: "NeurIPS 2022", url: "https://arxiv.org/abs/2203.15556", key: "hoffmann2022chinchilla" }
      ]
    },
    "sampling-bias": {
      idx: "LAB 37", cat: "G", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數學素養・抽樣偏差與代表性",
      papers: ["gender-shades", "imagenet"],
      citations: [
        { authors: "Meng, X.-L.", year: 2018, title: "Statistical Paradises and Paradoxes in Big Data (I)", venue: "Annals of Applied Statistics 12(2)", url: "https://doi.org/10.1214/18-AOAS1161SF", key: "meng2018bigdata" },
        { authors: "Squire, P.", year: 1988, title: "Why the 1936 Literary Digest Poll Failed", venue: "Public Opinion Quarterly", url: "https://doi.org/10.1086/269085", key: "squire1988literary" }
      ]
    },
    "error-bars": {
      idx: "LAB 38", cat: "G", grades: ["jh", "sh"], unesco: "以人為本思維", moe: "數學素養・信賴區間與不確定性",
      papers: ["scaling-laws"],
      citations: [
        { authors: "Cumming, G., & Finch, S.", year: 2005, title: "Inference by Eye: Confidence Intervals and How to Read Pictures of Data", venue: "American Psychologist 60(2)", url: "https://doi.org/10.1037/0003-066X.60.2.170", key: "cumming2005inference" },
        { authors: "Neyman, J.", year: 1937, title: "Outline of a Theory of Statistical Estimation Based on the Classical Theory of Probability", venue: "Phil. Trans. Royal Society A", url: "https://doi.org/10.1098/rsta.1937.0005", key: "neyman1937estimation" }
      ]
    },
    "chart-choice": {
      idx: "LAB 39", cat: "G", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數學與資訊・資料視覺化判讀",
      papers: ["why-hallucination"],
      citations: [
        { authors: "Cleveland, W. S., & McGill, R.", year: 1984, title: "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods", venue: "JASA 79(387)", url: "https://doi.org/10.1080/01621459.1984.10478080", key: "cleveland1984graphical" }
      ]
    },
    "percent-change": {
      idx: "LAB 40", cat: "G", grades: ["el", "jh", "sh"], unesco: "以人為本思維", moe: "數學素養・相對變化與基準點",
      papers: ["scaling-laws"],
      citations: [
        { authors: "Gigerenzer, G., Gaissmaier, W., Kurz-Milcke, E., Schwartz, L. M., & Woloshin, S.", year: 2007, title: "Helping Doctors and Patients Make Sense of Health Statistics", venue: "Psychological Science in the Public Interest", url: "https://doi.org/10.1111/j.1539-6053.2008.00033.x", key: "gigerenzer2007helping" },
        { authors: "Cole, T. J.", year: 2000, title: "Sympercents: Symmetric Percentage Differences on the 100 log_e Scale Simplify the Presentation of Log Transformed Data", venue: "The American Statistician", url: "https://doi.org/10.1080/00031305.2000.10474549", key: "cole2000sympercents" }
      ]
    },
    "distribution-shape": {
      idx: "LAB 41", cat: "G", grades: ["jh", "sh"], unesco: "以人為本思維", moe: "數學素養・資料分布與標準差",
      papers: ["vae", "ddpm"],
      citations: [
        { authors: "Anscombe, F. J.", year: 1973, title: "Graphs in Statistical Analysis", venue: "The American Statistician 27(1)", url: "https://doi.org/10.1080/00031305.1973.10478966", key: "anscombe1973graphs" },
        { authors: "Matejka, J., & Fitzmaurice, G.", year: 2017, title: "Same Stats, Different Graphs: Generating Datasets with Varied Appearance and Identical Statistics", venue: "ACM CHI 2017", url: "https://doi.org/10.1145/3025453.3025912", key: "matejka2017datasaurus" }
      ]
    },
    "regression-to-mean": {
      idx: "LAB 42", cat: "G", grades: ["jh", "sh"], unesco: "以人為本思維", moe: "數學與自然・回歸平均效應",
      papers: ["how-ai-learns"],
      citations: [
        { authors: "Galton, F.", year: 1886, title: "Regression Towards Mediocrity in Hereditary Stature", venue: "Journal of the Anthropological Institute 15", url: "https://doi.org/10.2307/2841583", key: "galton1886regression" },
        { authors: "Barnett, A. G., van der Pols, J. C., & Dobson, A. J.", year: 2005, title: "Regression to the Mean: What It Is and How to Deal with It", venue: "Int. Journal of Epidemiology", url: "https://doi.org/10.1093/ije/dyh299", key: "barnett2005regression" }
      ]
    },
    "model-scaling": {
      idx: "LAB 43", cat: "B", grades: ["jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・縮放定律與湧現能力辯論",
      papers: ["scaling-laws", "when-edge-ai"],
      citations: [
        { authors: "Kaplan, J., et al.", year: 2020, title: "Scaling Laws for Neural Language Models", venue: "arXiv:2001.08361", url: "https://arxiv.org/abs/2001.08361", key: "kaplan2020scaling" },
        { authors: "Schaeffer, R., Miranda, B., & Koyejo, S.", year: 2023, title: "Are Emergent Abilities of Large Language Models a Mirage?", venue: "NeurIPS 2023", url: "https://arxiv.org/abs/2304.15004", key: "schaeffer2023emergent" }
      ]
    },
    "ascii-animation": {
      idx: "LAB 44", cat: "C", grades: ["el", "jh", "sh"], unesco: "AI 技術與應用", moe: "資訊科技・取樣量化與數位表示",
      papers: ["alexnet", "perception-ai"],
      citations: [
        { authors: "Shannon, C. E.", year: 1949, title: "Communication in the Presence of Noise", venue: "Proc. IRE 37(1)", url: "https://doi.org/10.1109/JRPROC.1949.232969", key: "shannon1949sampling" },
        { authors: "Gray, R. M., & Neuhoff, D. L.", year: 1998, title: "Quantization", venue: "IEEE Trans. Information Theory 44(6)", url: "https://doi.org/10.1109/18.720541", key: "gray1998quantization" }
      ]
    }
  },
  gradeLabels: { el: "國小高年級", jh: "國中", sh: "高中大學" },
  paperTitles: {
    "dartmouth-1956": "1956｜「AI」這個詞，是誰在什麼時候取的？",
    "general-problem-solver": "1957｜第一個想「什麼問題都能解」的程式",
    "ai-winter": "1974｜AI 為什麼兩度被打入冷宮？",
    "deep-blue": "1997｜機器下贏西洋棋王，靠智慧還是蠻力？",
    "how-ai-learns": "2000｜AI 到底怎麼學？五種學法一次看懂",
    "random-forests": "2001｜為什麼一群笨樹投票，反而更準？",
    "neural-language-model": "2003｜詞為什麼要有「位置」？",
    "reducing-dimensionality-2006": "2006｜深網路為什麼以前練不動？",
    "imagenet": "2009｜為什麼先蓋題庫，比發明模型重要？",
    "alexnet": "2012｜2012 年，機器看圖為什麼突然大躍進？",
    "word2vec": "2013｜詞變成座標後，能加減嗎？",
    "vae": "2013｜教 AI 壓縮再畫出新圖（VAE）",
    "gan": "2014｜造假者和鑑定師對練，會發生什麼事？",
    "attention-bahdanau": "2014｜翻譯長句子，為什麼要先回頭看？",
    "resnet": "2015｜網路越深反而越笨？加一條捷徑就好",
    "alphago": "2016｜圍棋怎麼被機器下贏了？",
    "perception-ai": "2016｜機器看圖，分三種任務",
    "transformer": "2017｜Transformer：所有 AI 的共同引擎",
    "alphazero": "2017｜零棋譜，三天從零練成棋神",
    "gender-shades": "2018｜人臉辨識為什麼對深色女性最不準？",
    "bert": "2018｜左右兩邊一起讀，AI 才懂上下文",
    "gpt1": "2018｜先猜下一字讀遍網路，再學特定任務",
    "scaling-laws": "2020｜把模型做大十倍，真的會更強嗎？",
    "gpt3": "2020｜大到一定程度，不教就會做？",
    "ddpm": "2020｜從滿屏雜訊一點點擦出畫",
    "alphafold2": "2020｜預測蛋白質摺疊，困擾生物界 50 年",
    "clip": "2021｜圖片和文字怎麼對上同一個意思？",
    "stochastic-parrots": "2021｜大語言模型是「隨機鸚鵡」嗎？",
    "latent-diffusion": "2022｜在壓縮空間畫圖，筆電也跑得動",
    "why-ai-art-boom": "2022｜AI 畫圖為什麼突然爆紅？",
    "instructgpt": "2022｜模型為什麼從接龍變成聽得懂指令？",
    "when-multilingual": "2022｜AI 什麼時候開始聽懂中文和多語言？",
    "when-ai-listening": "2022｜AI 什麼時候開始真的「聽懂」人講話？",
    "why-chatgpt": "2022｜ChatGPT 為什麼這麼厲害？",
    "why-hallucination": "2023｜AI 為什麼會一本正經胡說八道？",
    "llama": "2023｜開源大模型的關鍵一步",
    "llava": "2023｜AI 怎麼邊看圖邊跟你聊天？",
    "dpo": "2023｜教 AI 偏好好回答，為什麼不用繞遠路？",
    "why-open-source-fast": "2023｜開源模型為什麼追得這麼快？",
    "when-ai-coding": "2023｜AI 什麼時候開始真的會寫程式？",
    "when-long-context": "2023｜AI 怎麼一次讀完整本書？",
    "when-ai-video": "2024｜AI 什麼時候開始能生出連貫影片？",
    "when-reasoning": "2024｜AI 開始會「先想再答」？",
    "when-computer-use": "2024｜AI 什麼時候開始會動手操作電腦？",
    "when-ai-agents": "2024｜什麼時候開始談「AI 代理」？",
    "ai-watermark": "2024｜怎麼知道這張圖是不是 AI 生成的？",
    "when-edge-ai": "2024｜AI 什麼時候能搬進手機與筆電離線跑？",
    "when-deep-research": "2025｜AI 什麼時候開始會自己做研究？",
    "when-world-model": "2025｜什麼是「世界模型」？",
    "why-nano-banana": "2025｜Nano Banana 改圖為什麼這麼強？",
    "sota-astra-pen": "2026｜媒體識讀案例：一枝筆聽聲辨字影片解析"
  }
};
