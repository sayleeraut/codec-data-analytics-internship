# E-Commerce Product Recommendation System

Suggests products from past purchases, with a small web app.

**Dataset:** Online Retail (541,909 rows from a UK gift shop, 2010-2011, CC BY 4.0) - [UCI 352](https://archive.ics.uci.edu/dataset/352/online+retail)

## Results
- Matrix factorisation (SVD) is best: Precision@10 0.073, Recall@10 0.060, NDCG@10 0.091.
- That is more than twice as good as recommending best-sellers (0.031, 0.020, 0.034).
- Models are judged only on new products bought in a later month.

![overview](images/overview.png)

![model comparison](images/model_comparison.png)

![dashboard](images/dashboard.png)

## Files
- `product_recommendation.ipynb`: the full analysis, already run with its outputs
- `app.py`: the Streamlit dashboard
- `images/`, `outputs/`: charts, and the result files the dashboard reads

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To repeat the analysis, open the notebook in Jupyter (Python 3.12) and choose **Run all**. The data downloads by itself.

## Limits
One shop, with many wholesale buyers. New customers need the popular list, because they have no history.
