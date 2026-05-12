import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os
import requests
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.db import run_query
from backend import queries

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    layout="wide",
    page_title="PHONEPE DATA ANALYSIS",
    page_icon="💜",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS  (matches screenshots: white bg,
# red bold headings, simple grey sidebar)
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Main background */
.main { background-color: #f5f5f5; }

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #f0f0f0 !important;
    border-right: 1px solid #e0e0e0;
}
section[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }

/* Red headings (case study titles) */
.red-title {
    color: #CC0000;
    font-size: 36px;
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 20px;
}
.red-title-sm {
    color: #CC0000;
    font-size: 22px;
    font-weight: 700;
    margin: 24px 0 12px 0;
}

/* KPI metric cards */
.kpi-row { display: flex; gap: 16px; margin-bottom: 24px; }
.kpi-card {
    flex: 1;
    background: white;
    border-radius: 10px;
    padding: 18px 20px;
    box-shadow: 0 1px 6px rgba(0,0,0,0.08);
    border-top: 3px solid #5F259F;
}
.kpi-label {
    font-size: 12px;
    color: #888;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin: 0 0 6px 0;
}
.kpi-value {
    font-size: 26px;
    font-weight: 800;
    color: #1a1a1a;
    margin: 0;
}
.kpi-unit {
    font-size: 13px;
    color: #5F259F;
    font-weight: 600;
}

/* Section divider */
hr { border: 0; border-top: 1px solid #e5e5e5; margin: 24px 0; }

/* Page title big */
.main-title {
    font-size: 40px;
    font-weight: 900;
    color: #1a1a1a;
    letter-spacing: -0.5px;
    margin-bottom: 4px;
}
.sub-title {
    font-size: 16px;
    color: #666;
    margin-bottom: 24px;
}

/* Plotly chart border */
div[data-testid="stPlotlyChart"] {
    background: white;
    border-radius: 10px;
    padding: 4px;
    box-shadow: 0 1px 6px rgba(0,0,0,0.06);
}

.block-container { padding-top: 2rem; padding-bottom: 2rem; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# GEOJSON LOADER  (downloads once, cached)
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOCAL_GEO = os.path.join(DATA_DIR, "india_states.geojson")

@st.cache_data(ttl=86400, show_spinner=False)
def load_geojson():
    if os.path.exists(LOCAL_GEO) and os.path.getsize(LOCAL_GEO) > 100:
        try:
            with open(LOCAL_GEO, "r", encoding="utf-8") as f:
                geo = json.load(f)
            if "features" in geo:
                return geo
        except:
            pass

    urls = [
        "https://raw.githubusercontent.com/iamspruce/India-GeoJSON/master/india_states.geojson"
    ]

    for url in urls:
        try:
            r = requests.get(url, timeout=20)
            if r.status_code == 200:
                geo = r.json()
                if "features" in geo:
                    os.makedirs(DATA_DIR, exist_ok=True)
                    with open(LOCAL_GEO, "w", encoding="utf-8") as f:
                        json.dump(geo, f)
                    return geo
        except:
            continue

    return None

geojson = load_geojson()

# ─────────────────────────────────────────────
# STATE NAME NORMALISATION
# (pulse uses slug names, GeoJSON uses proper)
# ─────────────────────────────────────────────
STATE_MAP = {
    "andaman-&-nicobar-islands": "Andaman and Nicobar",
    "andhra-pradesh": "Andhra Pradesh",
    "arunachal-pradesh": "Arunachal Pradesh",
    "assam": "Assam",
    "bihar": "Bihar",
    "chandigarh": "Chandigarh",
    "chhattisgarh": "Chhattisgarh",
    "dadra-&-nagar-haveli-&-daman-&-diu": "Dadra and Nagar Haveli and Daman and Diu",
    "delhi": "NCT of Delhi",
    "goa": "Goa",
    "gujarat": "Gujarat",
    "haryana": "Haryana",
    "himachal-pradesh": "Himachal Pradesh",
    "jammu-&-kashmir": "Jammu & Kashmir",
    "jharkhand": "Jharkhand",
    "karnataka": "Karnataka",
    "kerala": "Kerala",
    "ladakh": "Ladakh",
    "lakshadweep": "Lakshadweep",
    "madhya-pradesh": "Madhya Pradesh",
    "maharashtra": "Maharashtra",
    "manipur": "Manipur",
    "meghalaya": "Meghalaya",
    "mizoram": "Mizoram",
    "nagaland": "Nagaland",
    "odisha": "Odisha",
    "puducherry": "Puducherry",
    "punjab": "Punjab",
    "rajasthan": "Rajasthan",
    "sikkim": "Sikkim",
    "tamil-nadu": "Tamil Nadu",
    "telangana": "Telangana",
    "tripura": "Tripura",
    "uttar-pradesh": "Uttar Pradesh",
    "uttarakhand": "Uttarakhand",
    "west-bengal": "West Bengal",
}

def normalise(df, col="state"):
    df = df.copy()

    df[col] = df[col].astype(str).str.strip().str.lower()

    df[col] = df[col].replace(STATE_MAP)
    df[col] = df[col].str.title()

    df[col] = df[col].replace({
        "Andaman And Nicobar": "Andaman and Nicobar",
        "Nct Of Delhi": "NCT of Delhi",
        "Jammu & Kashmir": "Jammu & Kashmir",
        "Dadra And Nagar Haveli And Daman And Diu": "Dadra and Nagar Haveli and Daman and Diu"
    })

    return df


def india_map(df, loc_col, color_col, title, color_scale="Blues"):

    if geojson is None:
        st.error("GeoJSON not loaded")
        return px.bar(df, x=loc_col, y=color_col)

    # normalize state names
    df = normalise(df, loc_col)

    fig = go.Figure(data=go.Choropleth(

        geojson=geojson,

        featureidkey='properties.NAME_1',

        locations=df[loc_col],

        z=df[color_col],

        locationmode='geojson-id',

        colorscale=color_scale,

        marker_line_color='white',

        marker_line_width=0.8,

        colorbar=dict(
            title="Transaction Amount",

            thickness=15,

            len=0.5,

            bgcolor='rgba(255,255,255,0.7)'
        )
    ))

    fig.update_geos(

        visible=False,

        projection=dict(
            type='mercator'
        ),

        center=dict(
            lat=22,
            lon=80
        ),

        lataxis_range=[6, 38],

        lonaxis_range=[68, 98]
    )

    fig.update_layout(

        title=dict(
            text=title,
            x=0.5
        ),

        margin={"r":0,"t":40,"l":0,"b":0},

        height=600
    )

    return fig

#---------------------NAVIGATION----------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("", ["Home", "Business Case Study"])

# ---------------- HOME PAGE ----------------
if page == "Home":

    st.markdown("<div class='main-title'>📊 PHONEPE DATA ANALYSIS</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Executive Fintech Intelligence Dashboard</div>", unsafe_allow_html=True)

    k1 = run_query(queries.home_total_amount)
    k2 = run_query(queries.home_total_count)
    k3 = run_query(queries.home_total_users)
    k4 = run_query(queries.home_total_insurance)

    c1,c2,c3,c4 = st.columns(4)

    with c1:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>₹ Total Transaction Value</div><div class='kpi-value'>{k1['amt'][0]} Trillion</div></div>", unsafe_allow_html=True)

    with c2:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>📈 Total Transaction Count</div><div class='kpi-value'>{k2['cnt'][0]} Billion</div></div>", unsafe_allow_html=True)

    with c3:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>👥 Registered Users</div><div class='kpi-value'>{k3['usr'][0]} Million</div></div>", unsafe_allow_html=True)

    with c4:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>🛡 Insurance Value</div><div class='kpi-value'>{k4['ins'][0]} Billion</div></div>", unsafe_allow_html=True)

    st.markdown("---")

    left,right = st.columns([1.25,1])

    with left:
        mapdf = run_query(queries.home_map)
        mapdf = normalise(mapdf)

        st.subheader("🗺 India Statewise Transaction Heatmap")

        figmap = india_map(
            mapdf,
            loc_col="state",
            color_col="total_amount",
            title="",
            color_scale="Blues"
        )
        st.plotly_chart(figmap, use_container_width=True)

    with right:

        st.subheader("💜 PhonePe Fintech Snapshot")

        st.image(
            "https://download.logo.wine/logo/PhonePe/PhonePe-Logo.wine.png",
            width=300
        )

        topst = run_query(queries.home_top_states)
        pay = run_query(queries.home_payment_split)
        trend = run_query(queries.home_year_trend)

        st.markdown("### 📍 Quick Intelligence Stats")

        st.info(
            f"🏆 Highest Transaction State: "
            f"{mapdf.sort_values('total_amount', ascending=False).iloc[0]['state']}"
        )

        st.info(
            f"💰 Peak Transaction Value: ₹ "
            f"{round(mapdf['total_amount'].max()/1000000000,2)} Billion"
        )

        st.info(
            f"📊 Active States Tracked: "
            f"{mapdf['state'].nunique()}"
        )

        st.info(
            f"🛡 Insurance Penetration Value: "
            f"{k4['ins'][0]} Billion"
        )

        st.subheader("📌 Top 5 Data Driven Observations")

        obs1 = mapdf.sort_values(
            "total_amount",
            ascending=False
        ).iloc[0]

        obs2 = topst.iloc[0]

        obs3 = pay.sort_values(
            "total_amount",
            ascending=False
        ).iloc[0]

        st.success(
            f"1. {obs1['state']} leads India with the highest digital transaction volume."
        )

        st.success(
            f"2. Total insurance related transaction value has crossed ₹ {k4['ins'][0]} Billion."
        )

        st.success(
            f"3. {obs2['state']} is the strongest performing state in PhonePe ecosystem."
        )

        st.success(
            f"4. {pay.shape[0]} major payment categories are actively contributing to platform growth."
        )

        st.success(
            f"5. '{obs3['transacion_type']}' is the most dominant payment category by value."
        )

    st.markdown("---")

    l1, l2 = st.columns(2)

    with l1:

        figtrend = px.line(
            trend,
            x="year",
            y="total_amount",
            markers=True,
            title="📈 Yearly Transaction Trend",
            color_discrete_sequence=["#5F259F"]
        )

        st.plotly_chart(
            figtrend,
            use_container_width=True
        )

    with l2:

        figtop = px.bar(
            topst,
            x="state",
            y="total_amount",
            title="🏆 Top Performing States",
            color_discrete_sequence=["#5F259F"]
        )

        st.plotly_chart(
            figtop,
            use_container_width=True
        )

    figpie = px.pie(
        pay,
        names="transacion_type",
        values="total_amount",
        hole=0.5,
        title="💳 Payment Category Share"
    )

    st.plotly_chart(
        figpie,
        use_container_width=True
    )

# ---------------- BUSINESS PAGE ----------------
elif page == "Business Case Study":

    st.markdown("<h1 style='text-align:center;'>PHONEPE DATA ANALYSIS</h1>", unsafe_allow_html=True)
    st.markdown("<h2>Business Case Study</h2>", unsafe_allow_html=True)

    option = st.selectbox("Select any Question", [
        "1. Decoding Transaction Dynamics on PhonePe",
        "2. Device Dominance and User Engagement Analysis",
        "3. Insurance Penetration and Growth Potential Analysis",
        "4. Market Expansion Opportunity Analysis",
        "5. Payment Category Popularity Analysis",
        "6. Top District / Pincode Transaction Hotspots",
        "7. User Growth and Retention Trend"
    ])

    # ==========================================================
    # CASE 1
    # ==========================================================
    if "1." in option:
        st.markdown("<h1 style='color:red;'>Total Transaction Amount Analysis</h1>", unsafe_allow_html=True)

        c1,c2 = st.columns(2)
        year = c1.selectbox("Year",[2018,2019,2020,2021,2022,2023,2024])
        quarter = c2.selectbox("Quarter",[1,2,3,4])

        df = run_query(queries.transaction_map)
        top = run_query(queries.top_transaction_states)
        trend = run_query(queries.transaction_trend)

        df = normalise(df)
        st.plotly_chart(india_map(df, "state", "total_amount", "", "Blues"), use_container_width=True)

        a,b = st.columns(2)
        a.plotly_chart(px.bar(top,x="state",y="total_amount",title="Top Transaction States"),use_container_width=True)
        b.plotly_chart(px.line(trend,x="year",y="total_amount",markers=True,title="Yearly Trend"),use_container_width=True)

    # ==========================================================
    # CASE 2
    # ==========================================================
    elif "2." in option:
        st.markdown("<h1 style='color:red;'>User Engagement Analysis</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.device_dominance)
        d2 = run_query(queries.registered_users_state)
        d3 = run_query(queries.app_opens_state)

        c1,c2 = st.columns(2)
        c1.plotly_chart(px.bar(d1,x="state",y="total_users",title="User Distribution by State",color="total_users"),use_container_width=True)
        c2.plotly_chart(px.bar(d2,x="state",y="users",title="Registered Users"),use_container_width=True)

        d3 = normalise(d3)
        st.plotly_chart(india_map(d3, "state", "opens", "", "Purples"), use_container_width=True)

    # ==========================================================
    # CASE 3
    # ==========================================================
    elif "3." in option:
        st.markdown("<h1 style='color:red;'>Insurance Growth Potential</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.insurance_map)
        d2 = run_query(queries.top_insurance_states)
        d3 = run_query(queries.insurance_growth)

        d1 = normalise(d1)
        st.plotly_chart(india_map(d1, "state", "insurance_amount", "", "Greens"), use_container_width=True)

        c1,c2 = st.columns(2)
        c1.plotly_chart(px.bar(d2,x="state",y="insurance_amount"),use_container_width=True)
        c2.plotly_chart(px.line(d3,x="year",y="insurance_amount",markers=True),use_container_width=True)

    # ==========================================================
    # CASE 4
    # ==========================================================
    elif "4." in option:
        st.markdown("<h1 style='color:red;'>Market Expansion Opportunity</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.market_expansion)
        d2 = run_query(queries.untapped_states)

        st.plotly_chart(px.scatter(d1,x="users",y="total_amount",text="state",
                                   size="users",title="User Base vs Transaction Value"),
                        use_container_width=True)

        st.plotly_chart(px.bar(d2,x="state",y="users",title="Untapped High User States"),
                        use_container_width=True)

    # ==========================================================
    # CASE 5
    # ==========================================================
    elif "5." in option:
        st.markdown("<h1 style='color:red;'>Payment Method Popularity</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.payment_count_popularity)
        d2 = run_query(queries.payment_amount_popularity)
        d3 = run_query(queries.state_payment_category)

        c1,c2 = st.columns(2)
        c1.plotly_chart(px.pie(d1,names="transacion_type",values="total_count",hole=0.5),use_container_width=True)
        c2.plotly_chart(px.pie(d2,names="transacion_type",values="total_amount",hole=0.5),use_container_width=True)

        d3 = normalise(d3)

        state = st.selectbox("Select a State",sorted(d3["state"].dropna().unique()))
        filt = d3[d3["state"]==state]
        st.plotly_chart(px.line(filt,x="transacion_type",y="total_amount",markers=True),use_container_width=True)

    # ==========================================================
    # CASE 6
    # ==========================================================
    elif "6." in option:
        st.markdown("<h1 style='color:red;'>Top Transaction Hotspots</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.top_district_hotspots)
        d2 = run_query(queries.top_pincode_hotspots)

        c1,c2 = st.columns(2)
        c1.plotly_chart(px.bar(d1,x="entity_name",y="total_amount",title="Top Districts"),use_container_width=True)
        c2.plotly_chart(px.bar(d2,x="entity_name",y="total_amount",title="Top Pincodes"),use_container_width=True)

    # ==========================================================
    # CASE 7
    # ==========================================================
    elif "7." in option:
        st.markdown("<h1 style='color:red;'>User Growth and Retention Trend</h1>", unsafe_allow_html=True)

        d1 = run_query(queries.user_growth_trend)
        d2 = run_query(queries.user_open_trend)
        d3 = run_query(queries.top_engaged_states)

        c1,c2 = st.columns(2)
        c1.plotly_chart(px.line(d1,x="year",y="total_users",markers=True,title="User Growth"),use_container_width=True)
        c2.plotly_chart(px.line(d2,x="year",y="total_opens",markers=True,title="App Opens Trend"),use_container_width=True)

        st.plotly_chart(px.bar(d3,x="state",y="total_opens",title="Top Engaged States"),use_container_width=True)