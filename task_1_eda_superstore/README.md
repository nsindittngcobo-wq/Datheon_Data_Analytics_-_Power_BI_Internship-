# Task 1: Exploratory Data Analysis (EDA) on Superstore Retail Sales

**Programme:** Datheon Data Analytics & Power BI Internship (`DT-2026-1H6IC`)  
**Prepared by:** Nsindiso Ngcobo  
**Deliverable:** Jupyter Notebook (`.ipynb`) with data cleaning code, visualisations, and 5 annotated executive findings  
**Tools:** Python (`Pandas`, `Matplotlib`, `Seaborn`), Jupyter Notebook

---

## 1. Objective & Problem Statement

This project performs an exploratory data analysis (EDA) on the **Superstore Sales** dataset (`10,800` order line records across `5,015` unique orders) to evaluate commercial sales distributions and profitability drivers. Specifically, the analysis examines:
* **Customer purchase volume** across order lines and customer segments
* **Monthly seasonality** and longitudinal sales velocity
* **Category-wise and regional revenue & profit** performance
* **Discount sensitivity** and its impact on order-level profitability

---

## 2. Technical Approach & Workflow

Following the task specification, the analysis in the Jupyter Notebook executes five structured stages:

1. **Dataset Ingestion & Wrangling:** Loaded the Superstore Sales dataset into [Pandas](https://pandas.pydata.org/) and audited column schemas, record counts, and duplicate entries.
2. **Null-Value Profiling & Temporal Extraction:** Checked for missing/null values across all fields, parsed order and shipping dates into datetime objects, and extracted `Year-Month` periods for time-series grouping.
3. **Multi-Dimensional Aggregations:** Grouped transactional data by **Product Category**, **Region**, and **Customer Segment** to compute aggregate **Sales**, **Profit**, and **Profit Margin %**.
4. **Statistical Visualisations:** Built monthly sales velocity line plots and discount-vs-profit scatter plots using [Matplotlib](https://matplotlib.org/) and [Seaborn](https://seaborn.pydata.org/) to expose seasonal trends and discounting thresholds.
5. **Annotated Business Observations:** Documented data-cleaning rationale and **5 executive takeaways** directly in Markdown cells alongside the visual outputs.

---

## 3. Five Executive Takeaways

1. **Technology and Office Supplies Drive Net Profit:** **Technology** (**$836,154.03** sales; **$145,454.95** profit; **17.40%** margin) and **Office Supplies** (**$719,047.03** sales; **$122,490.80** profit; **17.04%** margin) generate **93.6%** of total profit, led by high-margin sub-categories such as **Copiers**, **Phones**, and **Accessories**.
2. **Furniture Suffers Severe Margin Compression:** Despite generating **$741,999.80** in sales (**32.3%** of total revenue), **Furniture** delivers only **$18,451.27** in net profit (**2.49%** margin) due to heavy cumulative losses in **Tables** (**-$17,725.48**; **-8.56%** margin) and **Bookcases** (**-$3,472.56**; **-3.02%** margin).
3. **Aggressive Discounting Directly Erodes Profitability:** Discount-vs-profit scatter analysis confirms a strong negative correlation between discount depth and net profit—once discounts exceed **20%**, transactions increasingly shift into net losses, particularly on bulky furniture items.
4. **Regional Profitability Diverges from Gross Volume:** The **West** region leads both top-line sales (**$725,457.82**) and net profit (**$108,418.45**; **14.94%** margin), whereas the **Central** region records the lowest profit margin (**7.92%**; **$39,706.36** profit on **$501,239.89** sales), trailing the **South** (**$46,749.43** profit) despite higher sales volume.
5. **Pronounced Q3–Q4 Seasonal Velocity:** Monthly purchase volume and revenue build steadily into **September** and peak sharply across **November and December**, followed by a consistent post-holiday contraction in **January and February**.

---

## 4. How to Run the Notebook

1. Clone the repository and open the Task 1 folder in VS Code:
   ```bash
   git clone [https://github.com/nsindittngcobo-wq/Datheon_Data_Analytics_-_Power_BI_Internship-.git](https://github.com/nsindittngcobo-wq/Datheon_Data_Analytics_-_Power_BI_Internship-.git)
   cd Datheon_Data_Analytics_-_Power_BI_Internship-

2. Install dependencies: pip install pandas matplotlib seaborn jupyter

3. Open the Jupyter Notebook (.ipynb) in your Task 1 folder and run all cells sequentially.