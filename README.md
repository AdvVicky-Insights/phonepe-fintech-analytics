-------This project transforms raw PhonePe Pulse data into actionable business intelligence insights using data analytics and visualization techniques.---------

# phonepe-fintech-analytics

An end-to-end Data Analytics and Business Intelligence project built using PhonePe Pulse data.

This project transforms raw fintech transaction data into actionable business intelligence insights using Python, SQL, Streamlit, and interactive visualizations.

The dashboard provides deep insights into India's digital payment ecosystem, transaction growth, insurance penetration, user engagement, and market expansion opportunities.

---

# 🚀 Features

- Interactive India Transaction Heatmap
- State-wise Transaction Analysis
- User Growth & Engagement Analytics
- Insurance Penetration Insights
- Payment Category Popularity Analysis
- District & Pincode Hotspot Detection
- Business Intelligence Dashboard
- Dynamic Visualizations using Plotly
- PostgreSQL Database Integration
- End-to-End ETL Pipeline

---

# 🛠 Tech Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Streamlit
- Plotly
- GeoJSON
- Git & GitHub

---

#  Project Architecture

```text
PhonePe Pulse Data
        ↓
Data Extraction Pipeline
        ↓
Data Cleaning & Transformation
        ↓
PostgreSQL Database
        ↓
SQL Query Processing
        ↓
Streamlit Dashboard
        ↓
Business Intelligence Insights
```

---

#  Project Structure

```text
phonepe-pulse-analytics/
│
├── app/
│   ├── app.py
│   │
│   ├── data/
│   │   └── india_states.geojson
│   │
│   ├── backend/
│   │   ├── db.py
│   │   └── queries.py
│   │
│   └── datapipeline/
│       ├── agg_extraction.py
│       ├── map_extraction.py
│       ├── top_extraction.py
│       └── load_to_sql.py
│
├── pulse/ phone pay cole data 
│
│
├── README.md
├── requirements.txt
```

---

# 📊 Dashboard Modules

## 🗺 Transaction Dynamics Analysis
Analyzes state-wise transaction volume, yearly growth trends, and top-performing regions using interactive India heatmaps and analytics charts.

## 👥 User Engagement Analysis
Tracks registered users, app opens, and user engagement distribution across Indian states.

## 🛡 Insurance Penetration Analysis
Identifies insurance transaction growth patterns and potential expansion opportunities in emerging markets.

## 📈 Market Expansion Opportunity Analysis
Detects high-user but low-transaction states to identify untapped fintech growth opportunities.

## 💳 Payment Category Popularity Analysis
Analyzes transaction categories and payment method distribution across regions.

## 📍 Top Transaction Hotspots
Identifies top-performing districts and pincodes contributing to the highest transaction activity.

## 📊 User Growth & Retention Trend
Tracks yearly user growth and app engagement trends across the PhonePe ecosystem.

---

# 📈 Business Case Study Insights

## 1. Transaction Dynamics Analysis
- Maharashtra, Karnataka, and Telangana contribute the highest digital transaction volume.
- Rapid year-over-year growth indicates strong UPI adoption across India.

## 2. User Engagement Analysis
- Southern states show higher app engagement and registered user activity.
- App opens strongly correlate with transaction volume.

## 3. Insurance Penetration Analysis
- Insurance-related digital transactions are steadily increasing.
- Emerging states indicate untapped insurance market opportunities.

## 4. Market Expansion Opportunities
- Several high-user states still show lower transaction value, indicating business expansion potential.
- Fintech companies can target these regions for customer acquisition strategies.

## 5. Payment Category Analysis
- Peer-to-peer and merchant payments dominate the ecosystem.
- Different payment categories show varying growth patterns across states.

## 6. Hotspot Detection
- Major metro districts and pincodes generate the highest transaction concentration.
- Urban fintech penetration remains significantly higher than rural regions.

## 7. User Growth Trend
- Registered users and app opens have consistently increased over the years.
- Strong growth trends indicate increasing trust in digital payment platforms.

---

# 📊 Dashboard Preview
## 🏠 Home Dashboard
## 🗺 India Transaction Heatmap
## 📈 Business Intelligence Dashboard

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/phonepe-pulse-analytics.git
```

## 2️⃣ Navigate to Project Folder

```bash
cd phonepe-pulse-analytics
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Configure Database

Create a PostgreSQL database and update the database connection URL inside:

```text
backend/db.py
database/load_to_sql.py
```

---

## 5️⃣ Run Data Loading Pipeline

```bash
python database/load_to_sql.py
```

---

## 6️⃣ Launch Streamlit Dashboard

```bash
streamlit run frontend/app.py
```

---

# 📌 Key Skills Demonstrated

- Data Analytics
- Business Intelligence
- Data Cleaning & Transformation
- SQL Query Optimization
- Interactive Dashboard Development
- ETL Pipeline Development
- Geospatial Visualization
- Fintech Data Analysis
- PostgreSQL Integration
- Data Storytelling

---

# 🔒 Security Note

Sensitive credentials such as database URLs and passwords should be stored securely using environment variables or `.env` files and must not be exposed in public repositories.

---

# 👨‍💻 Author

## VigneshKumar

Advocate | Data Scientist | Legal AI & Analytics

Passionate about building AI-powered systems, analytics dashboards, and real-world intelligent solutions for public impact.

---

# ⭐ If you found this project useful, consider giving it a star!# phonepe-fintech-analytics
End-to-end FinTech Data Analytics Platform using Python, PostgreSQL, SQL, Streamlit,  and GeoSpatial Visualization for analyzing PhonePe Pulse transaction trends, user engagement, insurance growth, and market expansion opportunities across India.
