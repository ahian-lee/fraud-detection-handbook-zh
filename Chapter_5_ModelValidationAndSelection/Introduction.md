(Model_Validation_And_Selection)=
# 引言

预测模型的目标是对*新*数据，即未用于训练模型的数据，作出准确预测。我们把这种能力称为模型的*泛化能力（generalization ability）*。模型在新数据上预期能达到的预测性能称为*泛化性能（generalization performance）*或*测试性能（test performance）*。我们要最大化的正是这一性能。

模型在训练数据上的预测性能称为*训练性能（training performance）*，它往往难以反映泛化性能。通过调整模型的超参数（hyperparameters），可以控制模型对训练数据的拟合程度。如果选择让模型紧密拟合训练数据的超参数，例如增强模型的表达能力，通常会损害泛化性能。这种现象称为*过拟合（overfitting）*。我们在 {ref}`Baseline_FDS_Performances_Simulation` 节就观察到决策树出现这种现象。不限深度的决策树能检出训练集中的所有欺诈交易，但在测试集上的欺诈检出率很低，甚至低于深度为 2 的决策树。

评估预测模型泛化能力的标准方法称为*验证（validation）*。验证时，将历史数据分成两组。第一组用于训练，第二组称为*验证集（validation set）*，用于评估（验证）模型的泛化能力。图 1 再次给出了第 2 章 {ref}`ML_For_CCFD` 节中概括验证方法的示意图。

![信用卡欺诈检测的机器学习流程](images/baseline_ML_workflow_subset2.png)
<p style="text-align: center;">
图 1. 用机器学习检测信用卡欺诈的基线方法。验证过程（上方绿框）利用验证集估计不同预测模型的泛化能力。
</p>

借助验证集，我们可以在验证过程中估计不同预测模型的泛化能力，比较采用不同超参数、模型类别或特征工程（feature engineering）方法时模型的泛化表现。最后，选出估计泛化能力最好的模型，部署到生产环境。

在信用卡欺诈检测中，预测模型的目标更具体，即准确预测*未来*发生的交易。交易数据有先后顺序，因此划分训练集和验证集时需要格外谨慎。尤其要注意，验证集中的交易应发生在训练集中的交易*之后*。

> 译者注：这种按时间先后划分数据的做法属于时序验证（temporal validation）。训练时若使用当时尚不可得的未来信息，就会造成数据泄漏（data leakage）。

本章探讨适用于欺诈检测问题的验证策略。[第 5.2 节](Validation_Strategies)先介绍三种策略，即*留出法（hold-out）*、*重复留出法（repeated hold-out）*和*按时间顺序的滚动验证（prequential validation）*。[第 5.3 节](Model_Selection)再讨论如何利用模型选择和优化策略，更高效地搜索候选模型空间。
