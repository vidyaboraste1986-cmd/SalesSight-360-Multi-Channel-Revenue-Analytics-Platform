 SalesSight 360 – Multi-Channel Revenue Analytics Platform

End-to-End Sales Analytics | Python | SQL | MySQL | Power BI

 1. Project Overview

SalesSight 360 is an end-to-end business intelligence and revenue analytics platform designed to bring together sales, leads, opportunities, products, orders, payments, and sales representative data into a unified analytical solution.

The project transforms raw business data into meaningful insights using Python, SQL, MySQL, and Power BI to support data-driven business decisions.

 2. Business Objectives

- Analyze overall revenue and sales performance.
- Monitor sales pipeline and weighted pipeline.
- Evaluate lead conversion and win rates.
- Track sales representative performance.
- Identify revenue trends across regions and channels.
- Analyze product and order performance.
- Support sales forecasting and business planning.

 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data generation and ETL |
| Jupyter Notebook | Data exploration and cleaning |
| Pandas | Data manipulation |
| MySQL | Relational database |
| SQL | Business analysis and querying |
| Power BI | Interactive dashboards |
| DAX | KPI calculations and measures |
| Excel/CSV | Data storage and exchange |

 4. Project Structure


SalesSight-360/
│
├── 01_Raw_Data/
│   ├── leads.csv
│   ├── opportunities.csv
│   ├── orders.csv
│   ├── payments.csv
│   ├── products.csv
│   └── sales_reps.csv
│
├── 02_Notebooks/
│   ├── 01_Data_Generation.ipynb
│   └── 02_Data_Cleaning_ETL.ipynb
│
├── 03_Cleaned_Data/
│
├── 04_SQL/
│   └── salesight_analysis.sql
│
├── 05_PowerBI/
│   └── SalesSight_360_Dashboard.pbix
│
├── 06_Documentation/
│
├── 07_Presentation/
│
└── README.md


 5. Power BI Dashboard Modules

 5.1 Executive Overview

- Total Revenue
- Total Orders
- Pipeline Value
- Weighted Pipeline
- Win Rate
- Average Deal Size
- Monthly Revenue Trends
- Revenue by Region, Channel, and Product

 5.2 Funnel Analytics

- Total Leads
- Total Opportunities
- Closed Won Deals
- Opportunity Stage Funnel
- Lead Source Analysis
- Lead Conversion Performance

 5.3 Sales Representative Performance

- Sales Representative Performance
- Top 10 Sales Representatives
- Revenue by Sales Team
- Monthly Sales Targets
- Average Sales Cycle
- Individual Win Rates

 5.4 Forecast Analytics

- Pipeline Value
- Weighted Pipeline
- Revenue Performance
- Forecast Variance
- Monthly Weighted Forecast

 6. Database Design

Database Name: salesight360

Core Tables:

- sales_reps
- products
- leads
- opportunities
- orders
- payments

Business Lifecycle:

Sales Reps → Leads → Opportunities → Orders → Payments

7. Key Business KPIs

| KPI | Description |
|---|---|
| Total Revenue | Overall generated revenue |
| Total Orders | Number of orders |
| Pipeline Value | Value of active opportunities |
| Weighted Pipeline | Probability-adjusted pipeline |
| Win Rate | Percentage of successfully closed deals |
| Average Deal Size | Average value of won opportunities |
| Average Sales Cycle | Average time to close opportunities |
| Forecast Variance | Revenue compared with weighted pipeline |

 8. Project Workflow

1. Generate business datasets using Python.
2. Explore and clean raw data using Pandas.
3. Perform ETL operations using Jupyter Notebook.
4. Store structured data in MySQL.
5. Perform business analysis using SQL.
6. Develop DAX measures in Power BI.
7. Build interactive dashboards.
8. Generate actionable business insights.

 9. Data Quality Consideration

During the current MySQL import, only 892 of the 2,250 opportunity records were loaded.

The missing active opportunities were associated with NULL handling of `actual_close_date`.

The issue is documented so that pipeline and forecasting KPIs are not misleadingly calculated using incomplete data.

Planned Improvement: Correct the ETL NULL handling, reload all opportunity records, and validate the pipeline measures.

 10. Key Learning Outcomes

- End-to-end data analytics project development.
- Data cleaning and transformation using Python.
- Relational database design using MySQL.
- Advanced SQL business analysis.
- Power BI dashboard development.
- DAX measures and KPI creation.
- Business performance and sales funnel analysis.
- Data quality validation and documentation.

11. Future Enhancements

- Automate the ETL pipeline.
- Improve data quality validation.
- Add advanced revenue forecasting.
- Implement automated dashboard refresh.
- Develop predictive sales analytics.

 12. Author Information

Project:SalesSight 360 – Multi-Channel Revenue Analytics Platform

Domain: Data Analytics | Business Intelligence | Revenue Analytics

Technologies: Python | SQL | MySQL | Power BI

GitHub Repository: https://github.com/vidyaboraste1986-cmd/SalesSight-360-Multi-Channel-Revenue-Analytics-Platform/tree/main


Thank you for exploring SalesSight 360
