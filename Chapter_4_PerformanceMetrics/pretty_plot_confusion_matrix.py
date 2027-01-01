"""Independent GPLv3 implementation of the Chapter 4 plotting call only."""
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

def plot_confusion_matrix_from_data(truth, predictions, *, columns, ax, subtitle,
                                    cmap, cbar, pred_val_axis, **style):
    """Rows are predictions when pred_val_axis is 'lin'. Counts are unscaled."""
    counts = confusion_matrix(truth, predictions, labels=columns)
    rows_are_predictions = pred_val_axis == "lin"
    display = ConfusionMatrixDisplay(counts.T if rows_are_predictions else counts,
                                     display_labels=columns)
    display.plot(ax=ax, cmap=cmap, colorbar=cbar, values_format="d")
    if rows_are_predictions:
        ax.set(xlabel="True label", ylabel="Predicted label")
    ax.set_title(subtitle)
    return display
