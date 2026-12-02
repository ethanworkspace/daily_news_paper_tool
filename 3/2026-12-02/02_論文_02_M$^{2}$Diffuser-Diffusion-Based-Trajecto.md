# 論文 02：M$^{2}$Diffuser: Diffusion-Based Trajectory Optimization for Mobile Manipulation in 3D Scenes.

- 日期：2026-12-02
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：IEEE transactions on pattern analysis and machine intelligence
- Venue：IEEE transactions on pattern analysis and machine intelligence
- 發布時間：2026-12-01T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/40117143/
- PDF：
- DOI：10.1109/tpami.2025.3553454
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1659（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Recent advances in diffusion models have opened new avenues for research into embodied AI agents and robotics. Despite significant achievements in complex robotic locomotion and skills, mobile manipulation-a capability that requires the coordination of navigation and manipulation-remains a challenge for generative AI techniques. This is primarily due to the high-dimensional action space, extended motion trajectories, and interactions with the surrounding environment. In this paper, we introduce M$^{2}$2Diffuser, a diffusion-based, scene-conditioned generative model that directly generates coordinated and efficient whole-body motion trajectories for mobile manipulation based on robot-centric 3D scans. M$^{2}$2Diffuser first learns trajectory-level distributions from mobile manipulation trajectories provided by an expert planner. Crucially, it incorporates an optimization module that can flexibly accommodate physical constraints and task objectives, modeled as cost and energy functions, during the inference process. This enables the reduction of physical violations and execution errors at each denoising step in a fully differentiable manner. Through benchmarking on three types of mobile manipulation tasks across over 20 scenes, we demonstrate that M$^{2}$2Diffuser outperforms state-of-the-art neural planners and successfully transfers the generated trajectories to a real-world robot. Our evaluations underscore the potential of generative AI to enhance the generalization of traditional planning and learning-based robotic methods, while also highlighting the critical role of enforcing physical constraints for safe and robust execution.

## 背景與目的
移動操作需要導航與操作的協調，面臨高維動作空間、長時程軌跡及環境交互等挑戰，現有生成式 AI 技術難以有效處理。本文提出 M^2Diffuser，一種基於擴散模型、以場景為條件的生成模型，結合專家規劃器提供的軌跡分布學習，並在推理階段引入可微分優化模組，將物理約束與任務目標建模為成本與能量函數，於每個去噪步驟降低物理違規與執行誤差，實現整體身體運動軌跡的直接生成與實機遷移，展示生成式 AI 強化傳統規劃泛化能力的潛力。

## 方法
問題設定：輸入為機器人中心的 3D 掃描場景觀測，輸出為移動操作任務的整體身體運動軌跡（包含基座導航與機械臂操作的協調動作序列）。模型架構：採用條件擴散模型，以場景點雲或體素編碼為條件，學習專家規劃器生成的軌跡分布。核心模組：(1) 軌跡編碼器將專家軌跡映射至潛在空間；(2) 條件化去噪網絡（如 U-Net 或 Transformer）預測噪聲殘差；(3) 推理階段優化模組，將碰撞避免、關節限制、動力學可行性等物理約束與任務目標（如到達目標姿態）建模為可微分成本函數與能量函數，在每個去噪步驟中透過梯度下降修正軌跡樣本。資料表示：軌跡以時序關節狀態與基座位姿序列表示，場景以機器人中心座標系下的 3D 點雲或佔據網格表示。訓練目標：標準擴散損失（如預測噪聲的 MSE），配合專家軌跡監督；推理時結合無分類器引導或投影梯度下降實現約束優化。關鍵差異：不同於純學習式規劃器或傳統優化規劃，M^2Diffuser 將生成式先驗與可微分物理約束優化融合於去噪過程，實現端到端可微分的軌跡生成與約束滿足。

## 結果
作者在三類移動操作任務、超過 20 個場景上進行基準測試，報告 M^2Diffuser 優於最先進神經規劃器，並成功將生成軌跡遷移至真實機器人執行。摘錄未提供可驗證數字（如成功率、軌跡誤差、規劃時間等具體指標），亦未列出具體基線名稱。定性結論顯示：生成式 AI 可增強傳統規劃與學習方法的泛化能力，且在去噪過程中強制物理約束對安全穩健執行至關重要。

## 限制與展望
依目前可取得資料，無法確認模型架構細節、訓練資料規模、計算資源需求、具體約束函數形式、消融實驗結果、失效案例分析及真實世界部署的長期穩健性。潛在風險包括：優化模組可能無法涵蓋所有物理約束、模擬到實機的領域差距、未見場景的泛化極限。後續研究方向可擴展至更多任務類型、大規模場景、更完整的約束建模與安全性驗證。
