# 信用卡欺诈检测中的可复现机器学习：实践手册

**[从前言开始](reader/00.md) · [全书目录](reader/README.md) · [翻译进度](PROGRESS.md) · [术语表](TRANSLATION.md)**

**社区译本预审稿，欢迎指出译文、公式或术语问题。** 非官方简体中文译本，已完成逐节对照，尚待人工终审。详见[验收记录](CHECKS.md)。打开下面的 Markdown 即可阅读，无需启动 Python。每页可回到对应的 MyST 或 Notebook 源文件。原书中“目前”、预测和实验环境都以作者写作时为准。

一家发卡行每天只能核查有限数量的卡。一张卡连续触发十次告警，算十次命中，还是只占一个核查名额？要回答这个问题，先选对评估单位，再看模型排序。做支付反欺诈的读者可以从[卡片级 Top-k](reader/18.md)开始，接着看[时序验证](reader/22.md)与[重采样](reader/28.md)。

| 章节 | 阅读问题 |
|---|---|
| [1　全书概览](reader/01.md) | 如何阅读、运行和复核实验？ |
| [2　背景知识](reader/04.md) | 一笔交易如何进入欺诈检测系统？ |
| [3　快速入门](reader/09.md) | 怎样模拟交易、构造特征并建立基线？ |
| [4　评估指标](reader/15.md) | 阈值、排序和核查额度分别影响什么？ |
| [5　模型验证与选择](reader/21.md) | 标签晚到时，如何模拟上线当天的信息条件？ |
| [6　不平衡学习](reader/26.md) | 加权、重采样和集成分别改变了什么？ |
| [7　深度学习](reader/32.md) | 如何比较前馈网络、自编码器与序列模型？ |
| [共享函数](reader/38.md) · [参考文献](reader/39.md) | 代码如何复用，结论如何溯源？ |

原版尚未发布第 8 章。中文译者补充单独编排，示例只使用合成数据。

## 现代风控扩展篇（译者补充）

- [A　从共享设备到时序交易图](examples/graph.md) · [图特征和固定核查额度回放](examples/replay.py)
- [B　让研判助手给出可核对的证据](examples/llm.md) · [离线证据校验](examples/case_review.py)

- [GraphSAGE 单层前向传播](examples/sage.py) · [可验证奖励与组内优势](examples/rewards.py)

## 本地阅读与复现

本快照不附带原版 Pickle 结果文件，相关单元只能阅读已保存输出。若要复跑其他部分，请先阅读[材料和依赖说明](NOTICE.md)。验证脚本用审定时的文件摘要检查快照，一旦更改正文会提示重新复核。

编辑原章目录中的中文 Markdown 和 Notebook 正文，再生成 `reader/`。请勿直接修改生成页。下列 PowerShell 命令在仓库根目录运行，构建期间不执行 Notebook。

```powershell
uv venv .venv --python 3.12
uv pip install --python .venv -r requirements-reader.txt
$env:PYTHONUTF8 = "1"
$env:PATH = "$(Resolve-Path .venv/Scripts);$env:PATH"
python verify_translation.py
jupyter-book build . --all
python build_reader.py
python audit_reader.py
python check_site.py
python smoke.py
python examples/check_plot.py
python examples/replay.py
python examples/case_review.py
python examples/sage.py
python examples/rewards.py
```

浏览器打开 `_build/html/index.html`。审计脚本会另列待人工复核项。结构检查通过不能证明译文准确。冒烟测试只在内存中执行第 4 章的示例单元。全书实验沿用作者的 [requirements.txt](requirements.txt)，请另建兼容旧版依赖的环境。部分初始化单元会联网下载并执行代码，运行前请核查上游版本和来源。真实交易数据未随书提供。

## 原作与许可

Yann-Aël Le Borgne、Wissam Siblini、Bertrand Lebichot、Gianluca Bontempi 著，Université Libre de Bruxelles，2022。[英文在线版](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Foreword.html) · [固定原版 81cf7d1](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/tree/81cf7d1714bb7b2f5b496407d9055d91dc68dc25) · [署名与第三方素材](NOTICE.md)

本项目翻译正文、图题和导航，增加译者注、阅读版及辅助脚本。原书正文和图片及其中文改编采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)，第三方素材另见权利说明。代码沿用 [GNU GPLv3](LICENSE)。原作者及所属机构未为本译本背书。

## English

Community translation preview; corrections to terminology, mathematics and translation are welcome. This unofficial Simplified Chinese edition of *Reproducible Machine Learning for Credit Card Fraud Detection – Practical Handbook* has been checked against the source and awaits human editorial review. [Read the Markdown edition](reader/README.md) or open the linked notebooks for the original code and saved outputs. The source revision is pinned above. Translator notes and independent synthetic examples are separate from the authors’ findings. Chapter 8 was unpublished in this revision. No private transactions are included.

Build the site and regenerate Markdown with the commands above. The build skips notebook execution. The offline smoke test runs selected Chapter 4 cells only. The translation and original explanatory material use CC BY-SA 4.0. Code is licensed under GPLv3. Third-party rights remain with their owners. No endorsement is implied.

### Citation


```bibtex
@book{leborgne2022fraud,
title={Reproducible Machine Learning for Credit Card Fraud Detection - Practical Handbook},
author={Le Borgne, Yann-A{\"e}l and Siblini, Wissam and Lebichot, Bertrand and Bontempi, Gianluca},
url={https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook},
year={2022},
publisher={Universit{\'e} Libre de Bruxelles}
}
```

