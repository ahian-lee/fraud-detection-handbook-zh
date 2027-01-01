"""Replay the original notebook's three threshold plots offline, without saving."""
import json, sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

chapter=Path(__file__).resolve().parents[1]/"Chapter_4_PerformanceMetrics"
sys.path.insert(0,str(chapter))
from pretty_plot_confusion_matrix import plot_confusion_matrix_from_data
cells=json.loads((chapter/"ThresholdBased.ipynb").read_text("utf8"))["cells"]
for i in (2,4,6,8):
    exec("".join(cells[i]["source"]).removeprefix("%%capture"))
for axis, expected in zip(ax, [[[8,2],[0,0]],[[8,1],[0,1]],[[6,0],[2,2]]]):
    assert np.array_equal(axis.images[0].get_array(), expected)
plt.close("all")
print("3 prediction-row confusion matrices checked.")
