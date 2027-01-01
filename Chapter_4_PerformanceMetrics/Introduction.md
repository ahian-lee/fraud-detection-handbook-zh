(Performance_Metrics)=
# 引言

本章讨论如何评估欺诈检测系统（fraud detection system，FDS）的性能。直觉上，这件事似乎很简单。理想的欺诈检测系统应当尽可能多地把交易分对，并找出所有欺诈交易。因此，人们很容易想到，只要让错分交易所占的比例尽可能低就行了。这个比例称为*平均误分类率（mean misclassification error，MME）*。

我们很快就会看到，欺诈检测问题具有代价敏感（cost-sensitive）和类别不平衡（class imbalance）这两个特点，平均误分类率很难反映检测效果。举个简单的例子，在欺诈交易占 0.1% 的数据集上，一个把所有交易都判为正常的简单基线模型，准确率（accuracy）也能高达 0.99。欺诈检测领域的研究者普遍认识到了这一问题，因此常采用其他性能指标 {cite}`tharwat2020classification,dal2017credit,elkan2001foundations `。最常用的有*召回率（recall）*、*特异度（specificity）*、*精确率（precision）*、*F1 分数（F1 score）*、*受试者工作特征曲线下面积（AUC ROC）*和*平均精确率（Average Precision，AP）*。

> 译者注：按原文给出的欺诈交易占比 0.1% 计算，全部判为正常时，准确率应为 0.999。正文保留原值 0.99。

接下来几节将详细介绍这些指标，讨论各自的优缺点。我们会看到，尽管性能指标对评估欺诈检测系统至关重要，究竟该用哪一个，至今仍无共识。

召回率、特异度、精确率和 F1 分数统称为*基于阈值的指标（threshold-based metrics）*。这类指标有一个众所周知的局限。它们取决于决策阈值，而阈值在实践中很难确定，很大程度上受具体业务约束。人们常用 AUC ROC 作为补充，近来也开始用 AP。AUC ROC 和 AP 都力求用一个数概括系统在所有可能的决策阈值下的表现，因而称为*无阈值指标（threshold-free metrics）*。目前，AUC ROC 实际上已成为衡量欺诈检测准确性的标准指标 {cite}`chawla2009data,dal2015adaptive`。不过，近期研究表明，在欺诈检测这类类别极不平衡的问题中，AUC ROC 同样会误导判断 {cite}`muschelli2019roc`。研究者建议改用精确率–召回率曲线（Precision-Recall curve）和 AP {cite}`saito2015precision,boyd2013area`。

本章安排如下。[第 4.2 节](Threshold_Based_Metrics)先把欺诈检测表述为分类问题，详细介绍几种主要的基于阈值的指标。我们用一个简单的例子说明，为什么平均误分类率难以反映性能，以及为什么要考虑召回率、特异度、精确率和 F1 分数等其他指标。[第 4.3 节](Threshold_Free_Metrics)接着讨论 AUC ROC 和 AP 等无阈值指标的用法、优点和局限。[第 4.4 节](Precision_Top_K_Metrics)最后从实际运营的角度探讨欺诈检测问题，说明为什么要采用*卡片级 Top-k 精确率（Card Precision top-$k$，CP@k）*。
