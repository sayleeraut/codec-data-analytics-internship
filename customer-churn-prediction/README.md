# Customer Churn Prediction

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/customer-churn-prediction/churn_prediction.ipynb)

This project predicts which telecom customers are likely to cancel their subscription, so the retention team can contact them before they leave. It compares **Logistic Regression, Random Forest and XGBoost** and explains what drives churn.

## Goal

- Understand **who churns and why** (contract type, tenure, charges, services, payment method).
- Build and compare classifiers that flag at-risk customers, focusing on **recall** (catching churners) and **ROC-AUC**.
- Turn the findings into concrete retention actions.

## Dataset

**IBM Telco Customer Churn**: 7,043 customers and 21 columns (demographics, account information, subscribed services and a `Churn` Yes/No label).

- Source: [IBM/telco-customer-churn-on-icp4d](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/master/data/Telco-Customer-Churn.csv) (also on [Kaggle](https://www.kaggle.com/datasets/blastchar/telco-customer-churn))
- IBM published this as sample data for a California telecom provider. The company itself is fictional, but the data is modelled on realistic customer behaviour. It is the standard public benchmark for churn modelling.
- The notebook downloads the CSV directly from GitHub, so no manual download is needed.

## Tools

Python 3.12, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, XGBoost, Jupyter

## Approach

1. **Cleaning.** Converted `TotalCharges` from text to a number. Its 11 blank values belong to brand-new customers (tenure = 0), so I set them to 0. I also dropped the ID column and encoded the target.
2. **EDA.** Looked at churn rate, churn by contract type, internet service and payment method, the tenure and charges distributions, and a correlation heatmap.
3. **Preprocessing.** 80/20 stratified train/test split, then scaling and one-hot encoding inside a scikit-learn `Pipeline`, so nothing leaks from the test set.
4. **Class imbalance.** The data has 26.5% churners. I used `class_weight="balanced"` and XGBoost's `scale_pos_weight`, so the models favour **recall**, because missing a churner costs more than an unnecessary retention offer.
5. **Modeling.** Logistic Regression, Random Forest and XGBoost, with 5-fold cross-validation and a randomized hyperparameter search for the two tree models.
6. **Evaluation.** Accuracy, precision, recall, F1 and ROC-AUC on the held-out test set, plus ROC curves, confusion matrices and feature importance.

## Results (test set, 1,409 customers)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| Logistic Regression | 0.738 | 0.504 | 0.783 | 0.614 | 0.841 |
| Random Forest (tuned) | 0.753 | 0.523 | 0.791 | 0.630 | 0.845 |
| **XGBoost (tuned)** | **0.752** | **0.522** | **0.805** | **0.633** | **0.848** |

**Best model: tuned XGBoost.** It reaches a ROC-AUC of 0.848 and catches **80.5% of churners**. All three models perform similarly, so Logistic Regression remains a good, easy-to-explain alternative.

| Churn by contract type | ROC curves |
|---|---|
| ![Churn by contract](images/churn_by_contract.png) | ![ROC curves](images/roc_curves.png) |

![Tenure and churn](images/tenure_churn.png)

![Feature importance](images/feature_importance.png)

## Key insights

- **Contract type is the biggest driver.** Month-to-month customers churn at **42.7%**, against 11.3% for one-year and **2.8%** for two-year contracts.
- **The first year is critical.** 53% of customers in their first 6 months churn. The median churner leaves after 10 months, while customers who stay have a median of 38 months.
- **Fiber optic customers churn twice as often as DSL customers** (41.9% against 19.0%), even though fiber is the premium service. This points to price or quality issues.
- **Electronic check payers churn at 45%**, about three times the rate of customers on automatic payments.
- Customers **without online security or tech support** are more likely to leave.

**Recommendations:** offer incentives to move month-to-month customers onto annual contracts, run an onboarding programme for the first 6-12 months, review fiber optic pricing and quality, encourage automatic payment, and bundle security and support add-ons.

## How to run

**In Google Colab (easiest):** click the *Open in Colab* badge above, then choose **Runtime → Run all**. The first cell installs any missing packages, and the data is downloaded automatically.

**Locally:**

```bash
git clone https://github.com/sayleeraut/codec-data-analytics-internship.git
cd codec-data-analytics-internship/customer-churn-prediction
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
jupyter notebook churn_prediction.ipynb
```

To re-run the whole notebook from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace churn_prediction.ipynb
```

Random seeds are fixed (`SEED = 42`), so the results are reproducible.

## Project structure

```
customer-churn-prediction/
├── churn_prediction.ipynb   # main notebook (executed, with outputs)
├── images/                  # charts saved by the notebook + results_table.csv
├── requirements.txt
└── README.md
```
