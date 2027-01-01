(Imbalanced_Learning)=
# 引言

不平衡学习（imbalanced learning）研究的是某一类的样本数远少于其他类的分类问题。从类别不平衡的数据集中学习并不容易，因为大多数学习算法在设计时都没有考虑不同类别样本数相差悬殊的情况。分类算法往往偏向多数类（majority class）样本，最终得到的系统对少数类（minority class）样本建模不足 {cite}`fernandez2018learning,chawla2009data,chawla2004special`。

信用卡欺诈检测就是一个类别不平衡问题，真实数据集中的欺诈交易占比可能低至 0.01\% {cite}`lucas2020credit,ECB2020,dal2015adaptive`。更广泛地看，电信、生物信息学、医学诊断等众多应用领域都会遇到类别不平衡的数据集。类别不平衡曾被列为数据挖掘和模式识别领域的十大难题之一 {cite}`JMLR:v18:16-365`。

针对这一问题，研究者已为常规学习算法和集成技术提出许多解决办法。不平衡学习技术大致可分为*代价敏感*和*重采样（resampling）*两类。*代价敏感*方法通过调整算法，让模型更倾向于检出少数类。这通常需要修改学习算法在训练阶段的优化目标。*重采样*方法则从数据入手，在运行训练算法之前增加一道预处理步骤，重新平衡数据集。重采样可以通过移除多数类样本（*欠采样*）、增加少数类样本（*过采样，oversampling*），或结合欠采样和过采样来实现 {cite}`fernandez2018learning,dal2015adaptive`。

本章安排如下。[第 6.2 节](Cost_Sensitive_Learning)先介绍代价敏感方法。[第 6.3 节](Resampling_Strategies)接着介绍重采样策略。[第 6.4 节](Ensembling_Strategies)最后介绍基于集成技术的方法。
