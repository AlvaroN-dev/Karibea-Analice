# Karibea-Analice
🛍️  **Karibéa Analytics Suite: E-commerce Data Engineering & BI**

This integrated project covers the entire data lifecycle: from the synthetic generation of transactions with complex business logic, through robust ETL processes to the cloud, to the implementation of Machine Learning models and strategic visualization in Power BI
1. **Generation:** Python scripts create realistic data (2015-2025).
2. **Processing:** An ETL pipeline processes the data in batches (Chunks).
3. **Storage:** PostgreSQL database deployed on Railway.
4. **Consumption:** Interactive dashboard in Power BI connected to the cloud.

## Main Features
* **Realistic Economic Context:** Simulation of Colombian annual inflation, VAT-free days, Black Friday, and bonus seasons.
* **Data Volume:** Generation of more than 10 years of transactional history and future projection.
* **Star Model:** Transformation of flat data into an optimized schema (```fact_sales```, ```dim_customers```, ```dim_products```).
* **Cloud Deployment:** Production database accessible remotely.
## Technological Stack
* **Language:** Python 3.11
* **Key Bookstores:**
1. ```pandas``` & ```numpy```: Data manipulation.
2. ```sqlalchemy``` & ```psycopg2```: Connection and ORM with database.
3. ```statsmodels:``` : SARIMA predictive model.
4. ```textblob```: NLP
## 1.Analytics Modules  (ML & AI)
### Sales Forecasting
Implementation of a SARIMA (Seasonal AutoRegressive Integrated Moving Average) model to project cash flow.
* **Achievement:** The model correctly detected the Christmas seasonality and the exponential growth trend.
* **Result:** Sales projection validated for the end of 2025 and all of 2026.
## 2. Sentiment Analysis (NLP)
Natural language processing engine for analyzing product reviews.
* **Enfoque Híbrido:** Algoritmo capaz de detectar jerga colombiana ("chimba", "tenaz") y emojis, clasificando reseñas en Positivas, Neutras o Negativas.
* **Impact:** Automatic detection of customer dissatisfaction.
## 3. Customer Segmentation (RFM)
User classification based on recency, frequency, and amount.
* Segments: VIP, Loyal, New Promises, At Risk.
