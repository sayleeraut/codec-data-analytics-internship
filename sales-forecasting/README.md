# Retail Sales Forecasting (SARIMA and Prophet)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/sales-forecasting/sales_forecasting.ipynb)

This project forecasts daily sales for **934 Rossmann drugstores** using **SARIMA (SARIMAX with promo and holiday regressors)** and **Facebook Prophet**. It includes trend and seasonality decomposition, promotion and holiday effects, a time-based evaluation, and a 48-day future forecast with confidence intervals.

## Goal

- Decompose the sales series into **trend, seasonality and residual**.
- Quantify the effect of **promotions, school and public holidays, Christmas and paydays**.
- Forecast daily sales and compare models with **MAE, RMSE and MAPE** on a **time-based** test split.
- Forecast the following 48 days with **95% confidence intervals**.

## Dataset

**Rossmann Store Sales**: real daily sales from 1,115 German Rossmann stores, 2013-01-01 to 2015-07-31 (1,017,209 rows), with `Promo`, `StateHoliday`, `SchoolHoliday` and `Open` flags.

- Original source: [Kaggle, Rossmann Store Sales](https://www.kaggle.com/competitions/rossmann-store-sales) (requires a login)
- Loaded from a public GitHub copy of the competition files: [elena-roff/time-series-prophet](https://github.com/elena-roff/time-series-prophet). The notebook downloads them directly, so no manual download is needed.
- `test.csv` (2015-08-01 to 2015-09-17) contains no sales, but includes the **real planned promo and opening calendar**. I use it as the known future inputs for the final forecast.

## Tools

Python 3.12, pandas, NumPy, Matplotlib, Seaborn, statsmodels (SARIMAX, seasonal decomposition), Prophet, Jupyter

## Approach

1. **Cleaning.** 180 stores are missing six months of data (July to December 2014). To avoid a fake dip in the total, I kept the **934 stores with complete history** and aggregated them into one daily series (€ millions).
2. **EDA.** Looked at promo uplift by weekday, holiday and Christmas effects, monthly and day-of-month patterns, and a decomposition of daily data (weekly seasonality) and weekly data (yearly seasonality).
3. **Features known in advance.** Share of stores open, promo, promo × weekday, school and public holidays, month-start and month-end (payday) flags.
4. **Time-based split.** I trained on data up to 2015-06-19 and tested on the **last 42 days** (2015-06-20 to 2015-07-31).
5. **Models.**
   - Seasonal-naive baseline (the same day two weeks earlier).
   - **SARIMAX**, with its order chosen by AIC on the training data: (2,0,2)(1,1,1,7).
   - **Prophet**, with separate weekly patterns for promo and non-promo weeks and a pre-Christmas holiday window.
   - The **average** of the two models.
6. **Future forecast.** Refit both models on all data and forecast 48 days ahead with 95% intervals.

## Results (test set: last 6 weeks)

| Model | MAE (€M/day) | RMSE (€M/day) | MAPE (open days) |
|---|---|---|---|
| Seasonal naive (t-14) | 0.402 | 0.597 | 6.88% |
| SARIMAX(2,0,2)(1,1,1,7) | 0.281 | 0.396 | 4.81% |
| Prophet (promo-aware) | 0.289 | **0.379** | 4.86% |
| **Average of SARIMAX + Prophet** | **0.277** | 0.381 | **4.74%** |

MAPE is computed on open days only. On Sundays sales are close to zero, so percentage errors on those days are meaningless.

**Best result:** the average of SARIMAX and Prophet, with a **MAPE of 4.74%**. That is **about 31% more accurate than the naive baseline**. Of the two single models, SARIMAX is best on MAE and MAPE, and Prophet on RMSE.

![Forecast vs actual](images/forecast_vs_actual.png)

![Future forecast](images/future_forecast.png)

| Promo effect by weekday | Holiday effects |
|---|---|
| ![Promo effect](images/promo_effect.png) | ![Holiday effects](images/holiday_effects.png) |

![Daily decomposition](images/decomposition_daily.png)

## Key insights

- **Promotions are the biggest lever: +40% sales per store on average.** The uplift is largest on **Monday (+58%)** and smallest on Friday (+22%), so stock and staff should be front-loaded at the start of a promo week.
- **Christmas** (10-24 December) brings **+51%** sales per store. The **day before a public holiday** brings +15% and the day after +12%. School holidays add +8%.
- **Paydays matter.** The first days of the month and the 29th-30th are clearly stronger.
- The underlying **trend is up about 4.5%** over two years, with a stable weekly and yearly rhythm.
- The key modelling step was adding **promo × weekday effects and payday flags**. Without them, neither model clearly beat the naive baseline.

## How to run

**In Google Colab:** click the badge above, then choose **Runtime → Run all**. The first cell installs `prophet` and `statsmodels` if needed, and the data downloads automatically (about 40 MB).

**Locally:**

```bash
git clone https://github.com/sayleeraut/codec-data-analytics-internship.git
cd codec-data-analytics-internship/sales-forecasting
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
jupyter notebook sales_forecasting.ipynb
```

To re-run everything from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace sales_forecasting.ipynb
```

The full run takes about 1 minute. Seeds are fixed for reproducibility.

**Note:** the brief allowed Holt-Winters as a fallback in case Prophet would not install. Prophet 1.5 installed without problems on Windows and Python 3.12, so the project uses SARIMA and Prophet as planned.

## Project structure

```
sales-forecasting/
├── sales_forecasting.ipynb   # main notebook (executed, with outputs)
├── images/                   # charts saved by the notebook + results_table.csv
├── requirements.txt
└── README.md
```
