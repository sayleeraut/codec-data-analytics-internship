# Data Analytics Internship Projects

Ten end-to-end data science projects by **Saylee Pravin Raut** for the Data Analytics internship at Codec Technologies Pvt. Ltd. Each folder has an executed Jupyter notebook, saved charts, a requirements file and its own README.

## Projects and results

| # | Project | Dataset | Best approach | Key result | Notebook |
|---|---|---|---|---|---|
| 1 | [Customer Churn Prediction](customer-churn-prediction/) | IBM Telco (7,043 customers; sample data) | Tuned XGBoost | ROC-AUC 0.848, recall 0.805 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/customer-churn-prediction/churn_prediction.ipynb) |
| 2 | [Sales Forecasting](sales-forecasting/) | Rossmann Store Sales (934 stores) | Average of SARIMAX and Prophet | MAPE 4.74% (naive baseline 6.88%) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/sales-forecasting/sales_forecasting.ipynb) |
| 3 | [Credit Risk Modeling](credit-risk-modeling/) | German Credit (1,000 applicants) | Logistic Regression + SMOTE | Recall 0.76, ROC-AUC 0.809 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/credit-risk-modeling/credit_risk_modeling.ipynb) |
| 4 | [Disease Risk Prediction (Diabetes)](disease-risk-prediction/) | Pima Indians Diabetes (768 patients) | XGBoost; Logistic Regression for screening | ROC-AUC 0.818; 87% sensitivity at threshold 0.37 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/disease-risk-prediction/diabetes_risk_prediction.ipynb) |
| 5 | [Market Basket Analysis](market-basket-analysis/) | Groceries (9,835 baskets) | Apriori and FP-Growth | 487 rules, top pair lift 4.64 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/market-basket-analysis/market_basket_analysis.ipynb) |
| 6 | [Twitter Sentiment Analysis](twitter-sentiment-analysis/) | Twitter US Airline Sentiment (14,640 tweets, 2015) | TF-IDF + Logistic Regression | 80% accuracy, 0.74 macro F1 (VADER: 57%, 0.53) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/twitter-sentiment-analysis/twitter_sentiment.ipynb) |
| 7 | [Fraud Detection](fraud-detection/) | Credit card transactions (284,807; anonymised) | Random Forest + SMOTE | PR-AUC 0.809; 53 of 74 frauds caught, 8 false alarms | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/fraud-detection/fraud_detection.ipynb) |
| 8 | [Employee Attrition Analysis](employee-attrition-analysis/) | IBM HR Analytics (1,470 fictional employees) | Logistic Regression | ROC-AUC 0.793; overtime is the strongest factor | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/employee-attrition-analysis/employee_attrition.ipynb) |
| 9 | [Social Media Engagement Dashboard](social-media-engagement-dashboard/) | Facebook Metrics (500 posts, 2014) | Engagement analysis | Status updates and photos engage best; links worst | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/social-media-engagement-dashboard/social_media_engagement.ipynb) |
| 10 | [Product Recommendation System](product-recommendation-system/) | Online Retail (541,909 rows) | Matrix factorisation (SVD) | NDCG@10 0.091 (best-sellers: 0.034) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/product-recommendation-system/product_recommendation.ipynb) |

Projects 6 to 10 also include a **Streamlit dashboard** (`app.py`).

## Highlights

| Churn by contract type | Sales forecast vs actual |
|---|---|
| ![Churn](customer-churn-prediction/images/churn_by_contract.png) | ![Forecast](sales-forecasting/images/forecast_vs_actual.png) |

| Effect of SMOTE on credit risk | Product association network |
|---|---|
| ![SMOTE](credit-risk-modeling/images/smote_effect.png) | ![Network](market-basket-analysis/images/association_network.png) |

| Sentiment dashboard | Fraud alert dashboard |
|---|---|
| ![Sentiment dashboard](twitter-sentiment-analysis/images/dashboard.png) | ![Fraud dashboard](fraud-detection/images/dashboard.png) |

## Tools

Python 3.12, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, XGBoost, imbalanced-learn, SHAP, statsmodels, Prophet, mlxtend, NetworkX, vaderSentiment, Streamlit, Jupyter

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

To open a dashboard (projects 6 to 10), run `streamlit run app.py` in that project's folder.

## Limitations

- Sales forecasting: some features were added after looking at errors on the 42-day test period, so the MAPE may be slightly optimistic.
- Credit risk: the final model was picked by comparing candidates on the test set, so its scores may be slightly optimistic.
- Disease risk: a learning project, not a medical tool. The data covers only adult women from one community.
- Twitter sentiment: the dashboard replays historical tweets from 2015. It is not a live feed.
- Employee attrition: the data is fictional, and the model misses about half of the leavers. It must not be used for decisions about real people.
- Fraud, social media and recommendations: each uses one historical dataset, so the results may not carry over to other companies or to today.
