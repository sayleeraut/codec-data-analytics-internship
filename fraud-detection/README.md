# Fraud Detection in Financial Transactions

Finds rare fraudulent card payments and shows them on an alert dashboard.

**Dataset:** Credit Card Fraud Detection (284,807 anonymised transactions, 2013) - [Kaggle page](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

## Results
- Random Forest + SMOTE: PR-AUC 0.809, precision 0.87, recall 0.72 on the later test period.
- It catches 53 of 74 frauds with only 8 false alarms, but just 52% of the fraud value.
- Isolation Forest and the autoencoder are far weaker (PR-AUC 0.03 and 0.07).

![overview](images/overview.png)

![test results](images/test_results.png)

![dashboard](images/dashboard.png)

## Files
- `fraud_detection.ipynb`: the full analysis, already run with its outputs
- `app.py`: the Streamlit dashboard
- `images/`, `outputs/`: charts, and the result files the dashboard reads

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To repeat the analysis, open the notebook in Jupyter (Python 3.12) and choose **Run all**. The data downloads by itself.

## Limits
Two days of data and 74 test frauds. The notebook downloads about 150 MB and takes a few minutes.
