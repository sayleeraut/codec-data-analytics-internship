# Real-Time Sentiment Analysis on Twitter Data

Measures public sentiment towards six US airlines and shows it on a live-style dashboard.

**Dataset:** Twitter US Airline Sentiment (14,640 real tweets, February 2015) - [Kaggle page](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment)

## Results
- 64% of tweets are negative; customer service is the top complaint.
- The trained model reaches 80% accuracy and 0.74 macro F1; VADER reaches 57% and 0.53.
- Its rolling negative share stays within about 3 points of human labels.

![model comparison](images/model_comparison.png)

![live monitor](images/live_monitor.png)

![dashboard](images/dashboard.png)

## Files
- `twitter_sentiment.ipynb`: the full analysis, already run with its outputs
- `app.py`: the Streamlit dashboard
- `images/`, `outputs/`: charts, and the result files the dashboard reads

## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
```
To repeat the analysis, open the notebook in Jupyter (Python 3.12) and choose **Run all**. The data downloads by itself.

## Limits
The dashboard **replays historical tweets**. It is not connected to live Twitter/X, which needs an API key and usually a paid plan.
