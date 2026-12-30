# Data Analytics Internship Projects

Five end-to-end data science projects by **Saylee Pravin Raut** for the Data Analytics internship at Codec Technologies Pvt. Ltd. Each folder has an executed Jupyter notebook, saved charts, a requirements file and its own README.

## Projects and results

| # | Project | Dataset | Best approach | Key result | Notebook |
|---|---|---|---|---|---|
| 1 | [Customer Churn Prediction](customer-churn-prediction/) | IBM Telco (7,043 customers; sample data) | Tuned XGBoost | ROC-AUC 0.848, recall 0.805 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/customer-churn-prediction/churn_prediction.ipynb) |
| 2 | [Sales Forecasting](sales-forecasting/) | Rossmann Store Sales (934 stores) | Average of SARIMAX and Prophet | MAPE 4.74% (naive baseline 6.88%) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/sales-forecasting/sales_forecasting.ipynb) |
| 3 | [Credit Risk Modeling](credit-risk-modeling/) | German Credit (1,000 applicants) | Logistic Regression + SMOTE | Recall 0.76, ROC-AUC 0.809 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/credit-risk-modeling/credit_risk_modeling.ipynb) |
| 4 | [Disease Risk Prediction (Diabetes)](disease-risk-prediction/) | Pima Indians Diabetes (768 patients) | XGBoost; Logistic Regression for screening | ROC-AUC 0.818; 87% sensitivity at threshold 0.37 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/disease-risk-prediction/diabetes_risk_prediction.ipynb) |
| 5 | [Market Basket Analysis](market-basket-analysis/) | Groceries (9,835 baskets) | Apriori and FP-Growth | 487 rules, top pair lift 4.64 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/market-basket-analysis/market_basket_analysis.ipynb) |

## Highlights

| Churn by contract type | Sales forecast vs actual |
|---|---|
| ![Churn](customer-churn-prediction/images/churn_by_contract.png) | ![Forecast](sales-forecasting/images/forecast_vs_actual.png) |

| Effect of SMOTE on credit risk | Product association network |
|---|---|
| ![SMOTE](credit-risk-modeling/images/smote_effect.png) | ![Network](market-basket-analysis/images/association_network.png) |

## Tools

Python 3.12, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, XGBoost, imbalanced-learn, SHAP, statsmodels, Prophet, mlxtend, NetworkX, Jupyter

## How to run

**Google Colab:** click a badge in the table, then choose **Runtime > Run all**. The datasets download automatically.

**Locally** (each project has its own requirements):

```bash
git clone https://github.com/sayleeraut/codec-data-analytics-internship.git
cd codec-data-analytics-internship/customer-churn-prediction
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

## Limitations

- Sales forecasting: some features were added after looking at errors on the 42-day test period, so the MAPE may be slightly optimistic.
- Credit risk: the final model was picked by comparing candidates on the test set, so its scores may be slightly optimistic.
- Disease risk: a learning project, not a medical tool. The data covers only adult women from one community.
