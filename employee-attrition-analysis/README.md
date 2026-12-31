# Employee Attrition Analysis

Shows which factors go with employees leaving, with an HR KPI dashboard.

**Dataset:** IBM HR Analytics Attrition (1,470 **fictional** employees) - [IBM GitHub](https://github.com/IBM/employee-attrition-aif360)

## Results
- 16% of employees left. Overtime (31% against 10%), first-year tenure (35%) and lowest pay (29%) stand out.
- Logistic Regression: test ROC-AUC 0.793, precision 0.56, recall 0.51.
- Age, gender and marital status are kept out of the model for fairness.

![attrition factors](images/attrition_factors.png)

![model factors](images/model_factors.png)

![dashboard](images/dashboard.png)

## Files
- `employee_attrition.ipynb`: the full analysis, already run with its outputs
- `app.py`: the Streamlit dashboard
- `images/`, `outputs/`: charts, and the result files the dashboard reads

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To repeat the analysis, open the notebook in Jupyter (Python 3.12) and choose **Run all**. The data downloads by itself.

## Limits
The data is fictional, and the model misses about half of the leavers. It must not be used for decisions about real people.
