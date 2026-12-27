# AI & ML Internship, Week 2: Supervised Machine Learning
Rubeena Parveen (24IT01), Intermediate track

## Completed
Tasks 05-08 with written interpretations inside each notebook, plus the stretch challenges for Tasks 05 (HistGradientBoosting benchmark), 06 (15 malignant samples) and 07 (polynomial degree).

| Task | Best model / result |
|---|---|
| 05 Regression (California Housing) | (fill in from your own run: best model, test RMSE and R2) |
| 06 Imbalanced classification (Breast Cancer) | Balanced logistic regression with tuned threshold; test recall 0.833, precision 1.0; CV recall 0.960 |
| 07 KNN and SVM (Wine) | SVM RBF (C = 10, gamma = 0.1): repeated CV accuracy 0.991 ± 0.020 (KNN 0.972 ± 0.032) |
| 08 Tree ensembles (Student data) | Random Forest on Set B: CV ROC-AUC 0.680; Set A with G1 and G2 reaches 0.978 |

## Main lessons
1. Accuracy alone is misleading on imbalanced data; use recall, precision and PR curves.
2. Scaling matters for KNN and SVM (Wine accuracy 0.705 to 0.951 in CV).
3. G1 and G2 inflate student results by about 0.30 ROC-AUC, so check which features exist at prediction time.
4. Small test sets are noisy, so use cross-validation to support conclusions.

## How to run
Each notebook runs on its own. In Colab, upload the notebook (Task 08 asks you to choose `student_clean.csv`), or open the folder locally, then:
    pip install -r requirements.txt
Run notebooks 05 to 08 (Restart and run all). Task 05 downloads California Housing, so it needs internet.

## Difficulties
(Write your own here.)
