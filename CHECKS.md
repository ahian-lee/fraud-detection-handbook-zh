# 审阅快照验收记录

[全书目录](reader/README.md) · [逐节译校](PROGRESS.md) · [材料取舍及限制](NOTICE.md)

原版固定提交为 `81cf7d1714bb7b2f5b496407d9055d91dc68dc25`。原始对照工作树和本审阅稿分开保留。下列检查在 Windows、Python 3.12、Jupyter Book 1.0.4.post1 和 Sphinx 7.4.7 环境完成。运行顺序和环境安装见 [README](README.md)。

| 命令 | 验收结果 |
|---|---|
| `python verify_translation.py` | 40 个源页与快照摘要一致。制作快照时另与完整工作树比较，21 个 Notebook 的 687 个代码单元、保存输出和元数据无改动。637 个 Markdown 单元中有部分新增材料替代说明。 |
| `jupyter-book build . --all` | 中文构建成功，禁用全书自动执行。 |
| `python build_reader.py` | 40 页、112 条文献、65 个锚点、108 张输出图。 |
| `python audit_reader.py` | 目录、标题、书目标签与本地 Markdown 目标检查通过。 |
| `python check_site.py` | 40 个 HTML 页面，3,242 个本地目标检查通过。 |
| `python smoke.py` | 内存执行第 4 章 11 个原始单元。误分类率依次为 0.2、0.1、0.2，ROC AUC 为 0.875。跳过联网初始化，未保存运行结果。 |
| `python examples/check_plot.py` | 在无界面模式下复跑三个阈值的绘图调用，逐项核对矩阵计数和行列方向。 |
| `python examples/replay.py` | 合成案例 AP 从 0.5 变为 0.8333，Top-2 精确率及召回率均维持 0.5。 |
| `python examples/sage.py` | 核对 d1、d2 的归一化向量、自环、采样上限、迟到记录与孤立点。 |
| `python examples/case_review.py` | 通过一条有证据的提案，七条异常提案转人工。 |
| `python examples/rewards.py` | 三种策略累计奖励依次为 3、−4、0，等分时的组内优势为零。 |

完整对照工作树采用固定 Git 原文审计，快照只携带复核后的摘要，不需要原仓库历史。摘要只能检出后续文件变化。原审计中 15 处数字写法差异已对照，包括 billion 与亿的换算、1.8 million 与 180 万、二分类、维度及 Seq-2-Seq。参考文献中六个网址去除了多余的 LaTeX 包装。

未执行完整模型训练、真实数据回放、远程 Notebook 初始化和 GitHub 在线渲染。未逐条检测外部网址。运行时旧版 Notebook 单元 ID 和本地内核提示不影响断言。作为社区译本预审稿发布，未进行独立人工终审。
