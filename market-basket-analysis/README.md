# Market Basket Analysis (Apriori vs FP-Growth)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sayleeraut/codec-data-analytics-internship/blob/main/market-basket-analysis/market_basket_analysis.ipynb)

This project finds **which grocery products are bought together** in nearly 10,000 real supermarket baskets. It compares **Apriori and FP-Growth** (`mlxtend`) on results and speed, generates **association rules** (support, confidence, lift), visualises them, and turns them into **business recommendations** for cross-selling, product placement and bundles.

## Goal

- Explore the transactions: top products and basket size distribution.
- Mine frequent itemsets with **Apriori** and **FP-Growth**, and compare their output and run time.
- Generate and visualise association rules: a top-rules chart, a support vs confidence scatter, and a network graph.
- Give **5+ actionable recommendations**.

## Dataset

**Groceries**: 30 days of real point-of-sale data from a German grocery store, with **9,835 baskets** and **169 product categories**. Published by Hahsler, Hornik and Reutterer (2006) and distributed with the R package [`arules`](https://cran.r-project.org/package=arules).

- Source: [stedy/Machine-Learning-with-R-datasets / groceries.csv](https://github.com/stedy/Machine-Learning-with-R-datasets/blob/master/groceries.csv). The notebook downloads it directly.

## Tools

Python 3.12, pandas, NumPy, Matplotlib, Seaborn, mlxtend (Apriori, FP-Growth, association rules), NetworkX, Jupyter

## Approach

1. **Cleaning.** Parsed the variable-length baskets, stripped stray spaces in product names (`"cream cheese "`), removed duplicates within baskets, and one-hot encoded the data with `TransactionEncoder`.
2. **EDA.** Top 20 products, a Pareto curve of product concentration, and the basket size distribution.
3. **Frequent itemsets** at min support 0.5% with both algorithms. They found **identical 1,001 itemsets**.
4. **Speed benchmark** over 9 support thresholds (0.1%-3%, median of 3 runs).
5. **Association rules** with min confidence 30%, giving **487 rules** (261 with lift > 2).
6. **Visualisation and recommendations.** Top rules by lift, a support vs confidence scatter, and a network graph of pair rules with lift ≥ 2.

## Results

**Apriori vs FP-Growth (same itemsets, different speed):**

| Min support | Frequent itemsets | Faster algorithm |
|---|---|---|
| 3% | 63 | Apriori (about 4× faster) |
| 1% | 333 | Apriori |
| 0.5% | 1,001 | about equal |
| 0.2% | 4,223 | FP-Growth (about 2×) |
| 0.1% | 13,492 | **FP-Growth (about 3× faster)** |

Exact timings vary slightly between runs. The full table is in `images/speed_comparison.csv`.

**Strongest rules (pairs):**

| Rule | Support | Confidence | Lift |
|---|---|---|---|
| ham → white bread | 0.5% | 19.5% | **4.64** |
| herbs → root vegetables | 0.7% | **43.1%** | 3.96 |
| berries → whipped/sour cream | 0.9% | 27.2% | 3.80 |
| napkins → hygiene articles | 0.6% | 11.7% | 3.54 |
| chicken → frozen vegetables | 0.7% | 15.6% | 3.25 |
| beef → root vegetables | **1.7%** | 33.1% | 3.04 |
| sliced cheese → sausage | 0.7% | 28.6% | 3.05 |

The top multi-item rule is {pip fruit, root vegetables} → {other vegetables, whole milk}, with lift 4.72.

![Top products](images/top_products.png)

![Top rules](images/top_rules.png)

| Support vs confidence | Apriori vs FP-Growth |
|---|---|
| ![Scatter](images/support_vs_confidence.png) | ![Speed](images/apriori_vs_fpgrowth.png) |

![Association network](images/association_network.png)

## Business recommendations

1. **Use whole milk as a traffic driver.** It appears in 25.6% of baskets and is the consequent of 44% of rules. Place dairy at the back of the store, and spend promotions on associated items rather than on milk.
2. **Create a "soup and roast" zone.** Put herbs and onions next to root vegetables (herbs → root vegetables, 43% confidence) and cross-promote vegetables at the meat counter (beef → root vegetables).
3. **Offer a sandwich or lunchbox bundle.** Ham + white bread (lift 4.6) and sliced cheese + sausage (lift 3.0).
4. **Run a dessert cross-sell.** Display whipped/sour cream next to berries (lift 3.8), with a seasonal coupon.
5. **Set up a baking corner.** Group butter, eggs, sugar, margarine and curd (lifts 2.7-2.8).
6. **Offer a quick-meal deal.** Chicken + frozen vegetables (lift 3.3).
7. **Place snacks at the checkout.** Group waffles, chocolate and long-life bakery products (lift 3.0).
8. **Adjust the household aisle.** Put napkins next to hygiene articles (lift 3.5).
9. **Grow small baskets.** 22% of baskets have one item and the median is 3, so "frequently bought together" prompts can raise basket size.

## Key insights

- Purchases are concentrated: the **top 20 products make up half** of all items bought.
- Baskets are small (median 3 items, mean 4.4), and 22% contain a single item.
- **Apriori and FP-Growth always agree on the results**. FP-Growth scales better as the support threshold drops.
- High-support rules reflect product popularity (milk, vegetables), while **high-lift rules** reveal specific shopping missions (cooking, sandwiches, desserts, baking).

## How to run

**In Google Colab:** click the badge above, then choose **Runtime → Run all**. The first cell installs `mlxtend` and `networkx`, and the data downloads automatically.

**Locally:**

```bash
git clone https://github.com/sayleeraut/codec-data-analytics-internship.git
cd codec-data-analytics-internship/market-basket-analysis
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
jupyter notebook market_basket_analysis.ipynb
```

To re-run everything from the command line:

```bash
jupyter nbconvert --to notebook --execute --inplace market_basket_analysis.ipynb
```

## Project structure

```
market-basket-analysis/
├── market_basket_analysis.ipynb   # main notebook (executed, with outputs)
├── images/                        # charts + speed_comparison.csv
├── requirements.txt
└── README.md
```
