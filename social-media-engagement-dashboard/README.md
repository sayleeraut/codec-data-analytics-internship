# Social Media Engagement Dashboard

Analyses likes, comments, shares and reach of Facebook posts and recommends what to post.

**Dataset:** Facebook Metrics (500 real posts of a cosmetics brand, 2014, CC BY 4.0) - [UCI 368](https://archive.ics.uci.edu/dataset/368/facebook+metrics)

## Results
- Status updates and photos have the best engagement rate (15.5% and 12.3%); links the worst (2.3%).
- Paid posts reach more people but do not raise the engagement rate.
- Day 4 is the best day; the hour shows no clear effect.

![content performance](images/content_performance.png)

![posting times](images/posting_times.png)

![dashboard](images/dashboard.png)

## Files
- `social_media_engagement.ipynb`: the full analysis, already run with its outputs
- `app.py`: the Streamlit dashboard
- `images/`, `outputs/`: charts, and the result files the dashboard reads

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To repeat the analysis, open the notebook in Jupyter (Python 3.12) and choose **Run all**. The data downloads by itself.

## Limits
The source does not say which weekday is "1" or which time zone is used. The dashboard uses Streamlit instead of Power BI or Tableau.
