"""Execute a small, offline notebook in memory. No remote initialization or saves."""
from pathlib import Path
import nbformat as nb
from nbclient import NotebookClient

source = Path("Chapter_4_PerformanceMetrics")
cells = []
for name, indices in [("ThresholdBased", [2,4,6,14,16,17,18]), ("ThresholdFree", [7,9,11,13])]:
    book = nb.read(source/(name+".ipynb"), as_version=4)
    cells += [book.cells[i] for i in indices]
test = nb.v4.new_notebook(cells=[
    nb.v4.new_code_cell("import numpy as np, pandas as pd, sklearn\nfrom sklearn import metrics"),
    *cells,
    nb.v4.new_code_cell("""
assert [compute_MME(true_labels,get_class_from_fraud_probability(fraud_probabilities,t))
        for t in [1,.5,.3]] == [.2,.1,.2]
assert np.allclose(performance_metrics['TPR'],TPR_list)
assert np.allclose(performance_metrics['FPR'],FPR_list)
print('MME and ROC verified, AUC =', metrics.auc(FPR_list, TPR_list))
""")])
NotebookClient(test, kernel_name="python3", timeout=90).execute()
print(len(cells), "original code cells.",test.cells[-1].outputs[0].text)
