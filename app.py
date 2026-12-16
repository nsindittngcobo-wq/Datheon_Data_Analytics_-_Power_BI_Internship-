import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Datheon Data Analytics & Power BI Portfolio",
    page_icon="📊",
    layout="wide",
)

# --- Header ---
st.title("📊 Data Analytics & Power BI Internship Portfolio")
st.markdown(
    "**Prepared by:** Nsindiso Ngcobo · **Programme:** Datheon Academy (`DT-2026-1H6IC`) · "
    "[View GitHub Repository](https://github.com/nsindittngcobo-wq/Datheon_Data_Analytics_-_Power_BI_Internship-)"
)
st.divider()

# --- Navigation Tabs ---
tab1, tab2, tab3, tab4 = st.tabs([
    "Task 1 · Superstore EDA",
    "Task 2 · Superstore BI Model",
    "Task 3 · Telco Churn & Cohorts",
    "Task 4 · Financial Margin Simulator",
])

# ==========================================
# TASK 1: SUPERSTORE EDA
# ==========================================
with tab1:
    st.subheader("Task 1: Exploratory Data Analysis on Superstore Retail Sales")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Order Line Records", "10,800")
    c2.metric("Unique Orders", "5,015")
    c3.metric("Total Gross Sales", "$2,297,201")
    c4.metric("Blended Profit Margin", "12.47%")

    col_a, col_b = st.columns(2)
    with col_a:
        df_cat = pd.DataFrame({
            "Category": ["Technology", "Office Supplies", "Furniture"],
            "Sales ($)": [836154.03, 719047.03, 741999.80],
            "Profit ($)": [145454.95, 122490.80, 18451.27],
            "Margin (%)": [17.40, 17.04, 2.49],
        })
        fig_cat = px.bar(
            df_cat,
            x="Category",
            y=["Sales ($)", "Profit ($)"],
            barmode="group",
            title="Revenue vs. Net Profit by Product Category",
            color_discrete_sequence=["#1e3a5f", "#2b6cb0"],
        )
        st.plotly_chart(fig_cat, use_container_width=True)

    with col_b:
        df_reg = pd.DataFrame({
            "Region": ["West", "East", "South", "Central"],
            "Sales ($)": [725457.82, 678781.24, 391721.90, 501239.89],
            "Profit ($)": [108418.45, 91522.78, 46749.43, 39706.36],
            "Margin (%)": [14.94, 13.48, 11.93, 7.92],
        })
        fig_reg = px.bar(
            df_reg,
            x="Region",
            y="Margin (%)",
            text="Margin (%)",
            title="Profit Margin (%) by Geographic Region",
            color="Margin (%)",
            color_continuous_scale="Blues",
        )
        fig_reg.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        st.plotly_chart(fig_reg, use_container_width=True)

    st.info(
        "**Key Finding:** Technology and Office Supplies generate **93.6%** of net profit, while "
        "Furniture suffers severe margin compression (**2.49%**) driven by >20% discounting on Tables and Bookcases."
    )

# ==========================================
# TASK 2: POWER BI STAR SCHEMA & KPI SUMMARY
# ==========================================
with tab2:
    st.subheader("Task 2: Interactive Power BI Executive Sales & Profit Model")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", "$2.30M", "+YoY Growth")
    c2.metric("Net Profit", "$286.4K", "12.47% Margin")
    c3.metric("Total Orders", "5,015", "$458.61 AOV")
    c4.metric("Top Profit Share", "93.6%", "Tech + Office Supplies")

    st.markdown("#### Star Schema Architecture & Segment Performance")
    df_seg = pd.DataFrame({
        "Segment": ["Consumer", "Corporate", "Home Office"],
        "Sales ($)": [1161401.34, 706146.37, 429653.15],
        "Profit ($)": [134119.21, 91979.13, 60298.68],
        "Profit Margin (%)": [11.55, 13.03, 14.03],
    })
    col1, col2 = st.columns([1.2, 1])
    with col1:
        fig_seg = px.bar(
            df_seg,
            x="Segment",
            y="Sales ($)",
            color="Profit Margin (%)",
            text="Profit Margin (%)",
            title="Revenue & Margin Efficiency by Customer Segment",
            color_continuous_scale="Blues",
        )
        fig_seg.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        st.plotly_chart(fig_seg, use_container_width=True)

    with col2:
        st.markdown(
            """
            **4-Table Normalized Star Schema:**
            - **`Fact Orders`**: Line-level `Sales`, `Profit`, `Quantity`, `Discount`, and foreign keys.
            - **`Dim Date`**: Continuous calendar table powering `SAMEPERIODLASTYEAR` YoY growth DAX.
            - **`Dim Product`**: Hierarchy across `Category → Sub-Category → Product Name`.
            - **`Dim Customer`**: Hierarchy across `Segment → Region → State → City`.
            """
        )

# ==========================================
# TASK 3: TELCO CHURN & COHORTS
# ==========================================
with tab3:
    st.subheader("Task 3: IBM Telco Customer Cohort & Churn Analytics")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Subscribers", "7,043")
    c2.metric("Overall Churn Rate", "26.54%", "1,869 churned")
    c3.metric("Churned ARPU", "$74.44", "vs. $61.27 retained")
    c4.metric("Monthly MRR Lost", "$139,131", "$1.67M annualised")

    col1, col2 = st.columns(2)
    with col1:
        df_cohort = pd.DataFrame({
            "Tenure Cohort": ["0–12 Months", "13–24 Months", "25–48 Months", "49–60 Months", "61+ Months"],
            "Churn Rate (%)": [47.44, 28.71, 20.39, 14.42, 6.61],
        })
        fig_coh = px.line(
            df_cohort,
            x="Tenure Cohort",
            y="Churn Rate (%)",
            markers=True,
            title="Subscriber Attrition Decay Across Tenure Cohorts",
        )
        fig_coh.update_traces(line_color="#1d4ed8", line_width=3, marker_size=9)
        st.plotly_chart(fig_coh, use_container_width=True)

    with col2:
        df_contract = pd.DataFrame({
            "Contract Type": ["Month-to-Month", "One Year", "Two Year"],
            "Churn Rate (%)": [42.71, 11.27, 2.83],
        })
        fig_con = px.bar(
            df_contract,
            x="Contract Type",
            y="Churn Rate (%)",
            text="Churn Rate (%)",
            title="Churn Rate (%) by Contract Commitment Tier",
            color="Churn Rate (%)",
            color_continuous_scale="Reds",
        )
        fig_con.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        st.plotly_chart(fig_con, use_container_width=True)

# ==========================================
# TASK 4: INTERACTIVE FINANCIAL & MARGIN SIMULATOR
# ==========================================
with tab4:
    st.subheader("Task 4: Corporate Financial & Margin Scenario Simulator")
    st.caption("Adjust the interactive What-If parameters below to stress-test corporate P&L margins in real time.")

    s1, s2, s3 = st.columns(3)
    price_adj = s1.slider("Price Adjustment (%)", -15.0, 15.0, 0.0, 0.5) / 100.0
    disc_adj = s2.slider("Discount Rate Change (%)", -20.0, 20.0, 0.0, 1.0) / 100.0
    cogs_adj = s3.slider("COGS Cost Change (%)", -15.0, 15.0, 0.0, 0.5) / 100.0

    # Baseline Microsoft Financial Sample totals
    base_gross_sales = 127931598.85
    base_discounts = 9205248.59
    base_net_sales = base_gross_sales - base_discounts   # ~$118.73M
    base_cogs = 101832648.00
    base_profit = base_net_sales - base_cogs             # ~$16.89M

    # What-If DAX-equivalent equations
    sim_gross = base_gross_sales * (1 + price_adj)
    sim_discounts = base_discounts * (1 + disc_adj)
    sim_net_sales = sim_gross - sim_discounts
    sim_cogs = base_cogs * (1 + cogs_adj)
    sim_profit = sim_net_sales - sim_cogs
    sim_margin = (sim_profit / sim_net_sales) * 100 if sim_net_sales else 0.0
    base_margin = (base_profit / base_net_sales) * 100

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Simulated Net Sales", f"${sim_net_sales/1e6:.2f}M", f"{((sim_net_sales-base_net_sales)/base_net_sales)*100:+.1f}% vs base")
    k2.metric("Simulated COGS", f"${sim_cogs/1e6:.2f}M", f"{cogs_adj*100:+.1f}% cost shift")
    k3.metric("Simulated Profit", f"${sim_profit/1e6:.2f}M", f"${(sim_profit-base_profit)/1e6:+.2f}M delta")
    k4.metric("Simulated Margin %", f"{sim_margin:.2f}%", f"{sim_margin - base_margin:+.2f} pts")

    fig_wf = go.Figure(go.Waterfall(
        orientation="v",
        measure=["relative", "relative", "relative", "total"],
        x=["Simulated Gross Sales", "Simulated Discounts", "Simulated COGS", "Simulated Net Profit"],
        y=[sim_gross / 1e6, -sim_discounts / 1e6, -sim_cogs / 1e6, sim_profit / 1e6],
        text=[f"${sim_gross/1e6:.1f}M", f"-${sim_discounts/1e6:.1f}M", f"-${sim_cogs/1e6:.1f}M", f"${sim_profit/1e6:.1f}M"],
        textposition="outside",
        increasing={"marker": {"color": "#2b6cb0"}},
        decreasing={"marker": {"color": "#dc2626"}},
        totals={"marker": {"color": "#0f2942"}},
    ))
    fig_wf.update_layout(title="Simulated Income Statement Waterfall Bridge ($ Millions)", yaxis_title="USD ($M)")
    st.plotly_chart(fig_wf, use_container_width=True)