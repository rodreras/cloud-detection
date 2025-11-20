import os
import pickle
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay


def plot_confusion_matrix_percent(confusion_matrix, labels, title="Confusion Matrix", save_path=None):
    # Calculate percentages
    cm_percent = confusion_matrix / confusion_matrix.sum() * 100

    # Create the display object
    disp = ConfusionMatrixDisplay(confusion_matrix=cm_percent, display_labels=labels)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    disp.plot(
        cmap='YlGn',
        ax=ax,
        values_format='.2f'  # Format with 2 decimals
    )

    ax.set_title(title)
    ax.set_xlabel('Predicted Label')
    ax.set_ylabel('True Label')

    if save_path:
        plt.savefig(save_path, dpi=90, bbox_inches='tight')
    plt.show()

def save_pickle(variable, filename, file_path = "../data/processed"):
    path = os.path.join(file_path, filename + ".pkl")
    with open(path, 'wb') as file:
        pickle.dump(variable, file)

def open_pickle(filename, file_path = "../data/processed"):
    path = os.path.join(file_path, filename + '.pkl')
    with open(path, 'rb') as file:
        pkl = pickle.load(file)
    return pkl

def normalized_difference(a, b):
    return (a - b) / (a + b + 1e-6)

def sound_warning():
    duration = 1  # seconds
    freq = 200  # Hz
    os.system('play -nq -t alsa synth {} sine {}'.format(duration, freq))
    os.system('spd-say "your program has finished"')