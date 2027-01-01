# 审阅稿的来源与材料处理

**仅供私下核验，未获另行确认请勿公开。** 本目录不含 Git 历史。中文改编以 Yann-Aël Le Borgne、Wissam Siblini、Bertrand Lebichot 和 Gianluca Bontempi 所著 [Reproducible Machine Learning for Credit Card Fraud Detection – Practical Handbook](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/tree/81cf7d1714bb7b2f5b496407d9055d91dc68dc25) 为基础。作者、合作机构、资助及致谢见[前言](Foreword.md)。原作者和机构未为本译本背书。

按[原版声明](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/blob/81cf7d1714bb7b2f5b496407d9055d91dc68dc25/README.md#license)，原作者拥有权利的正文、图片和中文改编采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。请保留原作和译本署名、许可链接与修改说明，以相同方式共享改编。原书代码与本项目新增代码采用 [GNU GPLv3](LICENSE)，下述第三方部分保留原有许可。

本版翻译正文、图题、导航，增加译注、阅读版及独立教程。引用和链接仅说明出处。外部原图未并入中文改编许可。以下决定只说明文件如何取舍，不保证其他使用方式已经获得授权。

| 位置 | 权利依据和本版处理 |
|---|---|
| 第 2 章 SEPA 两幅图 | [欧洲央行版权说明](https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html)要求准确标明来源，并对修改、销售和具名作者文件另列条件。保留图题与[第六份报告](https://www.ecb.europa.eu/press/cardfraud/html/ecb.cardfraudreport202008~521edb602b.en.html)链接，未附截图。 |
| 第 2 章论文统计与综述表 | 保留手册作者依据 Google Scholar 检索结果整理的年度统计图和来源说明。Priscilla 等人的综述表未查到单独转载许可，仅保留原书链接、图题与书目。 |
| 第 4 章混淆矩阵 | Wagner Cipriano 的[当前项目](https://github.com/wcipriano/pretty-print-confusion-matrix)标为 Apache-2.0，未将其追溯到手册所用的旧文件。未复制旧文件。以同名模块独立调用 scikit-learn 绘图，限本章接口。书中已保存的原实验图表保留，重画布局会不同。 |
| 第 5 章随机搜索、第 7 章随机失活 | [Bergstra 与 Bengio，2012](https://www.jmlr.org/papers/volume13/bergstra12a/bergstra12a.pdf)和[Srivastava 等，2014](https://www.jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf)首页列出作者版权。没有据此认定旧图可重发，改为论文链接和原创数值示意。 |
| 第 7 章优化器 | ML Cheatsheet 的 GIF 仅作外链，保留原书另列的 [CS231n](https://cs231n.github.io/neural-networks-3/) 来源，未复制或内嵌 GIF。 |
| 第 7 章与共享函数 | 原书中的 Attention 类基于 [IBM pytorch-seq2seq](https://github.com/IBM/pytorch-seq2seq/blob/master/seq2seq/models/attention.py)，依[项目许可](https://github.com/IBM/pytorch-seq2seq/blob/master/LICENSE)保留 [Apache License 2.0 全文](Apache-2.0.txt)。此部分沿用手册中引入的 PyTorch 实现，译者未改该类。 |
| 品牌及数据文件 | 不附机构标识、站点图标、统计脚本、5 个 Pickle 文件或原始真实交易。第 5.4、6.5 和 7.5 节依赖 Pickle 的单元保留代码和公开保存输出，未提供可直接重跑这些单元所需的二进制对象。 |

[扩展篇 A](examples/graph.md) 与[扩展篇 B](examples/llm.md)基于所列论文独立撰写。RiskControl、DGFraud 和相关项目仅用作参考。示例均为原创合成演示，无模型训练、支付权限或内部实习资料。
