# 中文译本工作规范（未发布）

- 原书：Reproducible Machine Learning for Credit Card Fraud Detection — Practical Handbook，Le Borgne、Siblini、Lebichot、Bontempi，2022。
- 上游：[Fraud-Detection-Handbook/fraud-detection-handbook](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook)
- 固定原版提交：`81cf7d1714bb7b2f5b496407d9055d91dc68dc25`。
- 正文与图片使用 CC BY-SA 4.0；Notebook 代码采用 GNU GPL v3.0。保留原 LICENSE 与原作者、原文链接、修改声明。第三方素材单独核对其权利声明。
- 以 _toc.yml 中发布的 7 章 37 节、前言和参考资料为准；不补写原书未发布的第8章，不虚构数据和实验。
- 保留 Markdown/MyST 结构、公式、LaTeX、引用 key、交叉引用、文件名、图片路径、代码单元及 Notebook 元数据。代码、数据、数值和原始运行输出不得因翻译而改变；英文专有名词首次出现附原文，后续统一。
- 译者补充解释须标注，不混进作者论述；历史数据不擅自更新。
- 逐节翻译、逐节对照、术语一致性和结构检查。发布前构建中文 Jupyter Book，并记录运行验证覆盖范围及未验证内容。不得将机器初稿称作人工审校最终版。
- 40 页已译并逐页对照，未发布。详见[译校进度](PROGRESS.md)及[验收记录](CHECKS.md)。
- 优先完成第4–6章（指标、时序验证、类别不平衡），随后其余章节，最终按原书顺序展示。两篇扩展各附独立的面试追问，不冒充原书内容。

## 术语约定（初始）

| 英文 | 中文 |
|---|---|
| payment card | 支付卡 |
| credit card | 信用卡 |
| fraud detection | 欺诈检测（反欺诈） |
| fraud investigator | 欺诈调查员 |
| transaction | 交易 |
| class imbalance | 类别不平衡 |
| false positive | 假正例（误报） |
| false negative | 假负例（漏报） |
| average precision (AP) | 平均精确率（AP） |
| card precision top-k (CP@k) | 卡片级 Top-k 精确率（CP@k） |
| cost-sensitive learning | 代价敏感学习 |
| resampling | 重采样 |
| concept drift | 概念漂移 |
| label delay | 标签延迟 |
| prequential validation | 按时间顺序的滚动验证（prequential validation） |
| feature engineering | 特征工程 |
| embedding | 嵌入 |
| ensemble | 集成 |
| reproducibility | 可复现性 |
| fraud / fraud prevention | 欺诈 / 反欺诈（欺诈防范） |
| chargeback | 拒付 |
| precision / recall | 精确率 / 召回率 |
| false positive rate / false negative rate | 误报率 / 漏报率 |
| temporal validation | 时序验证 |
| data leakage | 数据泄漏 |
| alert / investigation budget | 告警 / 人工核查额度 |
| card-not-present (CNP) | 无卡交易（CNP） |

以原目录下的中文 MyST 和 Notebook 为唯一编辑源，用 build_reader.py 生成 GitHub 阅读版。译者补充与原章分开。

## 审阅范围

社区译本预审稿。保留原版对照记录，材料变更与实测范围见 [NOTICE](NOTICE.md) 和 [CHECKS](CHECKS.md)。
