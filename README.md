# Cloud detection — Random Forest models

This repository contains code and artifacts used to evaluate Random Forest models for cloud detection using Sentinel data. The README below summarizes the main findings, dataset handling, model comparisons and next steps.

## Summary

All Random Forest models demonstrated strong performance, including the models presented in this report and those referenced in [1]. This consistent performance indicates that Random Forest is an effective and efficient approach for this problem domain and often removes the need for more complex, computationally intensive models.



## Environment Setup with UV

UV is a modern Python packaging tool that offers faster dependency resolution and installation compared to pip. Here's how to set up your environment:

### 1. Install UV

#### For Linux/macOS:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Create Virtual Environment

```bash
uv venv
```

### 3. Activate Virtual Environment

#### For Linux/macOS:
```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
uv sync
```

### 5. Lock Dependencies (for reproducibility)

```bash
uv lock
```


## Models and features

- Base Random Forest (bRF): used the 13 original Sentinel bands.
- Optimized Random Forest (oRF): augmented with 4 additional bands derived from feature engineering to increase the number of predictive variables. This augmentation did not lead to a statistically significant improvement in overall model performance.

Feature importance analysis highlighted the critical role of SWIR bands for cloud classification. Additionally, the NDSI (Normalized Difference Snow Index) — because of its constituent bands — showed unexpectedly high importance.

## Errors and confusion matrix analysis

Analysis of confusion matrices revealed that the `Shadow` class produced the most classification errors. This is likely due to its smaller representation in the dataset (approximately 4.5% of the total) and the larger spectral variability within that class.

Both trained models showed good accuracy and low Type I and Type II error rates. A critical next step for more robust validation is to acquire additional, independent data to rigorously assess generalization.

## Figures

Key figures from the analysis are located in `reports/figures`. They have been embedded below for convenience. If you're viewing this on GitHub or locally (with relative paths preserved), the images will render automatically.

### Feature importance (bRF)

![bRF feature importance](reports/figures/brf_feature_importance.png)

### ORF indexes feature importance

![oRF indexes feature importance](reports/figures/orf_indexes_feature_importance.png)

### New features correlation matrix

![New features correlation matrix](reports/figures/new_features_corr_matrix.png)

### Class distribution

![Class distribution](reports/figures/class_distribuition.png)

### Confusion matrices

![Confusion matrix — bRF (all classes)](reports/figures/confusion_matrix_brf_all_classes.png)

![Confusion matrix — bRF (clouds)](reports/figures/confusion_matrix_brf_clouds.png)

![Confusion matrix — oRF (all classes)](reports/figures/confusion_matrix_orf_all_classes.png)

![Confusion matrix — oRF (clouds)](reports/figures/confusion_matrix_orf_clouds.png)

### Spectral response by class

![Indices spectral response by class](reports/figures/indices_spectral_response_class.png)

## How to view the figures locally

1. From the project root, open this README in a Markdown viewer (GitHub, VS Code, etc.).
2. Ensure the relative path `reports/figures` exists in the repository (it does in this project). The images will render inline.

## Next steps / Validation

- Gather additional independent data to test generalization.
- Consider targeted augmentation or collecting more samples for under-represented classes (e.g., `Shadow`).

# Refactor

Improvements and future work:

- [ ] Advanced model interpretability
- [ ] Spatial data splittage
- [ ] Use modern architecture 

