# 前言

支付卡欺诈（payment card fraud）给商户、发卡机构和交易服务公司带来严峻挑战，每年造成的经济损失巨大，而且还在增长。据 2019 年《尼尔森报告》（Nilson Report），全球支付卡欺诈损失从 2011 年的 98.4 亿美元升至 2018 年的 278.5 亿美元。该报告预计，到 2027 年，这一数字将超过 400 亿美元 {cite}`NilsonReport2019`。

在支付卡交易中识别欺诈模式是公认的难题。支付卡交易产生的数据量持续增长，交易数据集往往样本多、维度高，还在不断在线更新。分析师单靠人工已经无法从中识别欺诈模式。因此，过去十年，研究者在设计支付卡欺诈检测（payment card fraud detection）技术时，越来越多地采用机器学习（machine learning，ML）方法，从海量数据中自动识别欺诈模式 {cite}`priscilla2019credit,carcillo2019combining,sadgali2018detection,dal2015adaptive`。

将机器学习技术引入支付卡欺诈检测系统，显著提高了系统发现欺诈的效率，也帮助支付处理服务商识别非法交易。尽管近年来欺诈交易笔数仍在增长，但欺诈损失占比从 2016 年开始下降。这一趋势的逆转与机器学习解决方案的日益普及有关 {cite}`NilsonReport2019`。除了帮助减少经济损失，部署基于机器学习的欺诈检测系统，也逐渐成为机构与企业赢得客户信任的必要举措。

用机器学习检测支付卡欺诈是一个新兴领域。研究者普遍认识到，这一领域反复出现的一个问题是，大多数已发表的研究都缺乏可复现性（reproducibility） {cite}`lucas2020credit,priscilla2019credit,patil2018survey,zojaji2016survey`。一方面，出于保密要求，支付卡交易数据无法公开共享，可供研究的数据很少。另一方面，作者在提供代码、让研究结果能够复现方面做得不够。

本书希望在支付卡欺诈检测技术的可复现基准评测方面迈出第一步。这一领域已发表的研究数量庞大，我们不可能逐一回顾并实现所有现有技术。根据与产业合作伙伴 Worldline 十年来的合作经验，我们选择重点介绍自己认为最重要的几项技术。

本书介绍的一些技术，例如应对类别不平衡（class imbalance）的方法和模型集成（ensemble）技术，被普遍视为设计信用卡（credit card）欺诈检测系统不可或缺的部分。除此之外，我们还将讨论一些文献覆盖较少、但值得更多关注的问题。其中既有建模过程中的设计选择，如采用哪些性能指标和验证策略，也有一些前景可观的预处理与学习方法，如特征嵌入（feature embeddings）和各类神经网络（neural networks）。

虽然本书以支付卡欺诈为重点，我们相信其中的大部分技术与讨论也能为其他欺诈检测领域的从业者提供帮助。

为了让读者能够复现实验，我们认为 Jupyter Book 比传统纸质书更适合本书。具体而言，所有包含代码的章节都以 Jupyter Notebook 呈现。读者既可以克隆仓库、在自己的计算机上独立执行这些 Notebook，也可以借助 Google Colab 或 Binder 在线执行。此外，本书开源，全部内容均公开在 GitHub 仓库中，读者可以通过 Issues 讨论书中内容，也可以通过 Pull Requests 提出修订或改进建议。

## 许可证

Notebook 中的代码采用 [GNU GPL v3.0 许可证](https://www.gnu.org/licenses/gpl-3.0.en.html) 发布。正文与图片采用 [CC BY-SA 4.0 许可证](https://creativecommons.org/licenses/by-sa/4.0/) 发布。

如需引用本书，可使用以下 BibTeX：

<pre>
@book{leborgne2022fraud,
title={Reproducible Machine Learning for Credit Card Fraud Detection - Practical Handbook},
author={Le Borgne, Yann-A{\"e}l and Siblini, Wissam and Lebichot, Bertrand and Bontempi, Gianluca},
url={https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook},
year={2022},
publisher={Universit{\'e} Libre de Bruxelles}
}
</pre>

## 作者

* [Yann-Aël Le Borgne](https://yannael.github.io/)（通讯作者 - yann-ael.le.borgne@ulb.be）- [比利时布鲁塞尔自由大学机器学习研究组](http://mlg.ulb.ac.be)。
* [Wissam Siblini](https://www.linkedin.com/in/wissam-siblini) - [Worldline Labs 机器学习研究](https://worldline.com)。
* [Bertrand Lebichot](https://b-lebichot.github.io/) - [卢森堡大学安全、可靠性与信任跨学科研究中心](https://wwwfr.uni.lu/snt)。
* [Gianluca Bontempi](https://mlg.ulb.ac.be/wordpress/members-2/gianluca-bontempi/) - [比利时布鲁塞尔自由大学机器学习研究组](http://mlg.ulb.ac.be)。

## 致谢

本书源于[比利时布鲁塞尔自由大学机器学习研究组](http://mlg.ulb.ac.be)与 [Worldline](https://worldline.com) 长达十年的合作。

* ULB-MLG 项目首席研究员：Gianluca Bontempi
* Worldline 研发经理：Frédéric Oblé

谨向合作期间在这一课题上工作的所有同事致谢：Olivier Caelen（ULB-MLG/Worldline）、Fabrizio Carcillo（ULB-MLG）、Guillaume Coter（Worldline）、Andrea Dal Pozzolo（ULB-MLG）、Jacopo De Stefani（ULB-MLG）、Rémy Fabry（Worldline）、Liyun He-Guelton（Worldline）、Gian Marco Paldino（ULB-MLG）、Théo Verhelst（ULB-MLG）。

这一合作得益于布鲁塞尔地区研究与创新机构 [Innoviris](https://innoviris.brussels) 自 2012 年至 2021 年提供的一系列资助。

* 2018—2021 年：*DefeatFraud：欺诈检测深度特征工程与学习方案的评估与验证*。Innoviris Team Up 计划。
* 2015—2018 年：*BruFence：用于自动化防御系统的可扩展机器学习*。Innoviris Bridge 计划。
* 2012—2015 年：*用于信用卡欺诈检测的自适应实时机器学习*。Innoviris Doctiris 计划。

双方目前仍在[面向数据科学的数据工程（Data Engineering for Data Science，DEDS）](https://deds.ulb.ac.be/) 项目框架内继续合作，该项目属于 Horizon 2020 的 Marie Skłodowska-Curie 创新培训网络（H2020-MSCA-ITN-2020）。

> 译者说明：本页为原书前言的简体中文翻译。文中时间、预测、研究背景与致谢均以原书版本为准。预测不代表已核实的当前数据。原作者及引用信息见上，原书：[英文前言](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/blob/81cf7d1714bb7b2f5b496407d9055d91dc68dc25/Foreword.md)。译文采用 CC BY-SA 4.0。
