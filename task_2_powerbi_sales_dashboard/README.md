# Task 2: Interactive Power BI Executive Sales & Profit Dashboard

## Project Overview
Multi-page interactive executive dashboard built in **Power BI Desktop** using the Superstore Retail Sales dataset to track revenue, profitability, regional performance, and year-over-year growth.

## Data Model & DAX Architecture
- **Schema Design:** Star Schema (`Fact Orders`, `Dim Customer`, `Dim Product`, `Dim Date`)
- **Key DAX Measures:**
  - `Total Sales = SUM('Fact Orders'[Sales])`
  - `Total Profit = SUM('Fact Orders'[Profit])`
  - `Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)`
  - `YoY Sales Growth %`

## Project Files & Visuals
- **Power BI Workbook (`.pbix`):** *Currently undergoing final layout refinement — will be uploaded to `powerbi/`.*
- **Executive PDF Report:** *Will be exported to `exports/` upon completion.*
- **Dashboard Screenshots:** *Will be added to `assets/` and embedded below.*