# 译校进度

> 以下为完整对照工作树的译校记录。审阅版材料替代、脚本及测试范围见 [NOTICE](NOTICE.md) 和 [CHECKS](CHECKS.md)。

原版 `81cf7d1714bb7b2f5b496407d9055d91dc68dc25`。按 4–6、1–3、7、前言、参考页推进。复核由同一会话另轮对照原文完成，未经人工审定。仅译 Markdown，图内英文、代码与运行输出保留原貌。构建与示例实测见[验收记录](CHECKS.md)。结构校验不代表译文通过。

断点：40/40 页已完成初译或既有译稿审校，并逐节对照原版复核。无待续正文。

| 节 | 原书页面 | 初译 | 原文对照二次复核 | 复核要点、例外及勘误 |
|---|---|---|---|---|
| 4.1 | [Introduction](Chapter_4_PerformanceMetrics/Introduction.md) | 完成 | 已对照 | 0.1% 欺诈占比对应 0.999，原文 0.99 保留并加注。核对三节链接。 |
| 4.2 | [ThresholdBased](Chapter_4_PerformanceMetrics/ThresholdBased.ipynb) | 完成 | 已对照 | 核对混淆矩阵方向、漏报与误报代价、BER。正文和代码阈值等号归类不同，BER 文字 TNR 应为 FPR，均加注。两个图 2 沿用原编号。 |
| 4.3 | [ThresholdFree](Chapter_4_PerformanceMetrics/ThresholdFree.ipynb) | 完成 | 已对照 | 核对 ROC 与 PR 坐标、AP 阶梯积分、两树排名反转。FPR 与核查容量的近似关系加注。 阈值 0.35 时召回率已升至 1，已注。 |
| 4.4 | [TopKBased](Chapter_4_PerformanceMetrics/TopKBased.ipynb) | 完成 | 已对照 | 逐项核对交易与卡片分母、日均及剔卡顺序。0.33 与输出 0.286 不符，剔卡后约 0.241。保留原公式 P_k(d) 和原文 group_by，注释代码实际写法。 |
| 4.5 | [Assessment_RealWorldData](Chapter_4_PerformanceMetrics/Assessment_RealWorldData.ipynb) | 完成 | 已对照 | 核对三图图题、模型顺序及 CP@100。原文 AP 曲线与提高阈值增加误报两处加注。 |
| 4.6 | [Summary](Chapter_4_PerformanceMetrics/Summary.md) | 完成 | 已对照 | 核对三指标的适用范围、互补关系与作者建议。 |
| 5.1 | [Introduction](Chapter_5_ModelValidationAndSelection/Introduction.md) | 完成 | 已对照 | 核对训练、验证、测试数据的时间关系与图题。保留过拟合通常损害泛化的限定。 补注时序验证与数据泄漏。 |
| 5.2 | [ValidationStrategies](Chapter_5_ModelValidationAndSelection/ValidationStrategies.ipynb) | 完成 | 已对照 | 核对 41 个 Markdown 单元、三个时间窗与各折方向。原文 standard variance 据 std(ddof=0) 译作标准差，并注明其与置信区间的区别。末尾原链接大小写 Prequential_Validation 与锚点不同，保留。 |
| 5.3 | [ModelSelection](Chapter_5_ModelValidationAndSelection/ModelSelection.ipynb) | 完成 | 已对照 | 核对参数网格、验证选出的参数与测试集最优参数。XGBoost 树数 10 与代码 50、树深 5 与代码 3 两处已注。保留原式下标。 图 3 图题现为普通 Markdown，引用保留。 |
| 5.4 | [ModelSelection_RealWorldData](Chapter_5_ModelValidationAndSelection/ModelSelection_RealWorldData.ipynb) | 完成 | 已对照 | 核对四模型、40 核并行条件及 CP@100 的实际结果与理论最优结果。 |
| 5.5 | [Summary](Chapter_5_ModelValidationAndSelection/Summary.md) | 完成 | 已对照 | 核对下一数据块的定义和随机搜索、欠采样的作用。置信区间沿用作者措辞，例外见 5.2。 |
| 6.1 | [Introduction](Chapter_6_ImbalancedLearning/Introduction.md) | 完成 | 已对照 | 核对 0.01% 及三节链接，区分修改训练目标与改变样本。 |
| 6.2 | [CostSensitive](Chapter_6_ImbalancedLearning/CostSensitive.ipynb) | 完成 | 已对照 | 核对 IR 分子为少数类、矩阵行是预测类别、误报代价为 IR。原文两处决策边界方向不同，已注。核对两组平衡准确率与 AP 下降。 |
| 6.3 | [Resampling](Chapter_6_ImbalancedLearning/Resampling.ipynb) | 完成 | 已对照 | 核对 57 个单元、3784 至 1892、AP 降低和组合顺序。IR 方向、fit、ENN、extend 返回值已注。组合采样段落的 fernandez2018learning 引用现已补齐反引号，示意代码原样保留。 |
| 6.4 | [Ensembling](Chapter_6_ImbalancedLearning/Ensembling.ipynb) | 完成 | 已对照 | 核对自助抽样覆盖率、漏报权重为 IR 倒数及模型最优参数。0.02 与 6.2 的近似值不同。原文把 IR=0.05/0.95 误作链接目标，工作区已按公式排版。加注区分外部重采样与模型内部机制。 |
| 6.5 | [Imbalanced_RealWorldData](Chapter_6_ImbalancedLearning/Imbalanced_RealWorldData.ipynb) | 完成 | 已对照 | 核对实验参数、三个指标、约 1% 与最高 20% 的不同含义。集成结果文件名与代码不符已注。0.01 为测试下限，不等于原始欺诈占比 0.25%。 加权 XGBoost 搜索正类权重，原文称不平衡比，已注。 |
| 6.6 | [Summary](Chapter_6_ImbalancedLearning/Summary.md) | 完成 | 已对照 | 核对三类技术、三组数据、AP 和 CP@100 不利结果，保留残差机制为作者推测。Summary_Performance_Metrics 目标在原版 4.6 未显式定义。 |
| 1.1 | [BookContent](Chapter_1_BookContent/BookContent.md) | 完成 | 已对照 | 核对 3 本书、11 项推荐文献与未出版标记。 |
| 1.2 | [BookContributions](Chapter_1_BookContent/BookContributions.md) | 完成 | 已对照 | 核对六项贡献。两处章节号与目录不符，原编号与链接保留，译者注说明。真实数据例外见 3.5。 |
| 1.3 | [HowToUse](Chapter_1_BookContent/HowToUse.ipynb) | 完成 | 已对照 | 核对 2021 年 1 月服务对照表及命令。 |
| 2.1 | [Introduction](Chapter_2_Background/Introduction.md) | 完成 | 已对照 | 核对报告年份、调查延迟及综述范围。 |
| 2.2 | [CreditCardFraud](Chapter_2_Background/CreditCardFraud.md) | 完成 | 已对照 | 核对场景和金额。79% 与图题口径不同，已注。 |
| 2.3 | [FDS](Chapter_2_Background/FDS.md) | 完成 | 已对照 | 核对五层管控、授权时点、拦截单笔与冻结整卡。 |
| 2.4 | [MachineLearningForFraudDetection](Chapter_2_Background/MachineLearningForFraudDetection.md) | 完成 | 已对照 | 核对 10 行综述、零一损失和八项挑战。检索区间与引言不同。修正第 4 章链接闭括号，目标不变。 图 4 图题现为普通 Markdown，两个引用保留。 |
| 2.5 | [Summary](Chapter_2_Background/Summary.md) | 完成 | 已对照 | 核对基准缺失与合作年限。 |
| 3.1 | [Introduction](Chapter_3_GettingStarted/Introduction.md) | 完成 | 已对照 | 核对导航与模拟条件。 |
| 3.2 | [SimulatedDataset](Chapter_3_GettingStarted/SimulatedDataset.ipynb) | 完成 | 已对照 | 核对 6 字段、5 步和 3 场景。标签同义词误写、圆心、编号覆盖已注。 图 2 补齐 HTML 段落结束标签。 |
| 3.3 | [BaselineFeatureTransformation](Chapter_3_GettingStarted/BaselineFeatureTransformation.ipynb) | 完成 | 已对照 | 核对 14 个特征和窗口。午夜、6 时边界、星期、月总笔数与日均、延迟期均有说明。 1.8 million 译为 180 万。 |
| 3.4 | [BaselineModeling](Chapter_3_GettingStarted/BaselineModeling.ipynb) | 完成 | 已对照 | 核对时间、叶节点分母和指标。函数名与调用不同已注。 注明交易级 AP 与卡片级 CP@k 的统计单位。 |
| 3.5 | [Baseline_RealWorldData](Chapter_3_GettingStarted/Baseline_RealWorldData.ipynb) | 完成 | 已对照 | 核对真实数据无法复现、5 图、排名与 20 核条件。注释随机抽卡分母。 |
| 3.6 | [Summary](Chapter_3_GettingStarted/Summary.md) | 完成 | 已对照 | 核对资源权衡和后两章衔接。原版 Summary_Performance_Metrics 锚点位于本页。 |
| 7.1 | [Introduction](Chapter_7_DeepLearning/Introduction.md) | 完成 | 已对照 | 核对静态数据上无预设优势、增量学习、联邦平均与堆叠集成的用途。原锚点 Deep_learning 与第 1 章链接大小写不同，保留。 |
| 7.2 | [FeedForwardNeuralNetworks](Chapter_7_DeepLearning/FeedForwardNeuralNetworks.ipynb) | 完成 | 已对照 | 对照 73 个单元。核对 BCE、Adam、早停 248/251 轮、162 个组合及测试结论。注释验证集命名、反向传播与参数更新、一二阶矩、随机失活及对数零点。保留作者对通用逼近的简述和优化器原路径。 |
| 7.3 | [Autoencoders](Chapter_7_DeepLearning/Autoencoders.ipynb) | 完成 | 已对照 | 核对编码器、解码器和重构目标，区分 W1A、W1B 与 W2。半监督实验 AP 从 0.646 升至 0.651，CP@100 从 0.28 降至 0.276，保留未见明显收益的结论。 |
| 7.4 | [SequentialModeling](Chapter_7_DeepLearning/SequentialModeling.ipynb) | 完成 | 已对照 | 对照 62 个单元。核对当前交易在序列末端、填充索引、卷积维度、LSTM 转置、注意力权重及加权和后的变换。保留模拟数据的 AP 劣势、网格搜索局限与未来工作。 |
| 7.5 | [RealWorldData](Chapter_7_DeepLearning/RealWorldData.ipynb) | 完成 | 已对照 | 核对四种网络参数，保留真实数据上序列模型 AP 更好、CP@100 相近、AUC ROC 较差。原文 Linear Regression 与上下文不符已注。 |
| 7.6 | [Summary](Chapter_7_DeepLearning/Summary.md) | 完成 | 已对照 | 核对五种架构的分类、异常检测低精确率、增量和联邦学习优势，保留作者判断的强度。 |
| 前言 | [Foreword](Foreword.md) | 已有稿修订 | 已对照 | 在既有译稿上复审。9.84、27.85、40 billion 美元分别对应 98.4、278.5、400 亿美元。保留预测与相关性措辞、两类许可、作者、资助及原版 BibTeX。保留已有译者说明。 |
| 参考1 | [shared_functions](Chapter_References/shared_functions.ipynb) | 完成 | 已对照 | 核对 46 个 Markdown 单元、首次使用章节与两段命令。保留函数标识符，注明连续两个同名标题下的单图与多图函数区别。 |
| 参考2 | [bibliography](Chapter_References/bibliography.md) | 完成 | 已对照 | 只翻译标题。bibliography 指令保持原样，书目由原书机制生成。 |

## 复核范围

- 先完成第 4–6 章，再处理第 1–3 章、第 7 章、前言和参考页。复核时从固定提交另取原文，检查段落、标题、列表、图注、表格、指标与数值，遇到正文与实现矛盾时对照代码或已保存输出。原图内文字、代码注释、输出表格和参考文献著录信息未改，6 个网址字段去除了多余的 LaTeX 包装。
- 术语采用误报（false positive）、漏报（false negative）、标签延迟（label delay）、卡片级 Top-k 精确率（CP@k）、时序验证（temporal validation）、数据泄漏（data leakage）及类别不平衡（class imbalance）。按时间顺序的滚动验证专指 prequential validation。拒付（chargeback）与授权拒绝含义不同，原版本次范围内未出现 chargeback，不将交易拦截误译为拒付。
- 工作区已有协作调整，以下以最终文件为准。2.4 和 5.3 各一处含引用的图题未套用原 HTML 居中标签，6.3 补齐一处引用标记，6.4 将原本误作链接的不平衡比排为公式。图题内容、图片路径、引用键及公式数值均保留。未改动原书第 8 章或补写其内容。
- 已运行 `python -X utf8 verify_translation.py`，检查 40 页，机械检查失败 0 项。另对 19 个 Markdown 文件和 21 个笔记本逐页比对，覆盖 637 个 Markdown 单元、687 个代码单元。剔除 Markdown 正文差异后，笔记本 JSON 与固定提交一致。原有 286 处数学表达式、224 处 MyST 引用与交叉引用、65 个显式锚点及 47 处 Markdown 图片目标均在相应页面或单元中保留。机械结果不证明译文语义正确，也不代表完成了构建或实测复现。

