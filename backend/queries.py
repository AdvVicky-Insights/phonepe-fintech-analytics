# =========================================================
# HOME PAGE KPI
# =========================================================

home_total_amount = """
SELECT COALESCE(ROUND((SUM(transacion_amount)/1000000000000)::numeric,2),0) AS amt
FROM "Agg_raw_data"
WHERE transacion_amount IS NOT NULL
"""

home_total_count = """
SELECT COALESCE(ROUND((SUM(transacion_count)/1000000000)::numeric,2),0) AS cnt
FROM "Agg_raw_data"
WHERE transacion_count IS NOT NULL
"""

home_total_users = """
SELECT COALESCE(ROUND((SUM(registered_users)/1000000)::numeric,2),0) AS usr
FROM "map_raw_data"
WHERE registered_users IS NOT NULL
"""

home_total_insurance = """
SELECT COALESCE(ROUND((SUM(transacion_amount)/1000000000)::numeric,2),0) AS ins
FROM "Agg_raw_data"
WHERE LOWER(transacion_type) LIKE '%insurance%'
"""

home_map = """
SELECT state,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY state
"""

home_year_trend = """
SELECT year,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY year
ORDER BY year
"""

home_top_states = """
SELECT state,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10
"""

home_payment_split = """
SELECT transacion_type,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY transacion_type
ORDER BY total_amount DESC
"""

# =========================================================
# CASE 1 TRANSACTION DYNAMICS
# =========================================================

transaction_map = """
SELECT state,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY state
"""

top_transaction_states = """
SELECT state,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10
"""

transaction_trend = """
SELECT year,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY year
ORDER BY year
"""

# =========================================================
# CASE 2 DEVICE / USER ENGAGEMENT
# =========================================================

device_dominance = """
SELECT state,
       SUM(transacion_count) AS total_users
FROM "Agg_raw_data"
GROUP BY state
ORDER BY total_users DESC
"""

registered_users_state = """
SELECT state,
       SUM(registered_users) AS users
FROM "map_raw_data"
WHERE registered_users IS NOT NULL
GROUP BY state
ORDER BY users DESC
"""

app_opens_state = """
SELECT state,
       SUM(app_opens) AS opens
FROM "map_raw_data"
WHERE app_opens IS NOT NULL
GROUP BY state
ORDER BY opens DESC
"""

# =========================================================
# CASE 3 INSURANCE
# =========================================================

insurance_map = """
SELECT state,
       SUM(transacion_amount) AS insurance_amount
FROM "Agg_raw_data"
WHERE LOWER(transacion_type) LIKE '%insurance%'
GROUP BY state
"""

top_insurance_states = """
SELECT state,
       SUM(transacion_amount) AS insurance_amount
FROM "Agg_raw_data"
WHERE LOWER(transacion_type) LIKE '%insurance%'
GROUP BY state
ORDER BY insurance_amount DESC
LIMIT 10
"""

insurance_growth = """
SELECT year,
       SUM(transacion_amount) AS insurance_amount
FROM "Agg_raw_data"
WHERE LOWER(transacion_type) LIKE '%insurance%'
GROUP BY year
ORDER BY year
"""

# =========================================================
# CASE 4 MARKET EXPANSION
# =========================================================

market_expansion = """
SELECT m.state,
       SUM(m.registered_users) AS users,
       COALESCE(SUM(a.transacion_amount),0) AS total_amount
FROM "map_raw_data" m
LEFT JOIN "Agg_raw_data" a
ON m.state = a.state
GROUP BY m.state
ORDER BY users DESC
"""

untapped_states = """
SELECT m.state,
       SUM(m.registered_users) AS users,
       COALESCE(SUM(a.transacion_amount),0) AS total_amount
FROM "map_raw_data" m
LEFT JOIN "Agg_raw_data" a
ON m.state = a.state
GROUP BY m.state
ORDER BY users DESC, total_amount ASC
LIMIT 10
"""

# =========================================================
# CASE 5 PAYMENT CATEGORY
# =========================================================

payment_count_popularity = """
SELECT transacion_type,
       SUM(transacion_count) AS total_count
FROM "Agg_raw_data"
GROUP BY transacion_type
ORDER BY total_count DESC
"""

payment_amount_popularity = """
SELECT transacion_type,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY transacion_type
ORDER BY total_amount DESC
"""

state_payment_category = """
SELECT state,
       transacion_type,
       SUM(transacion_amount) AS total_amount
FROM "Agg_raw_data"
GROUP BY state, transacion_type
"""

# =========================================================
# CASE 6 TOP HOTSPOTS
# =========================================================

top_district_hotspots = """
SELECT entity_name,
       SUM(amount) AS total_amount
FROM "top_raw_data"
WHERE level='District'
GROUP BY entity_name
ORDER BY total_amount DESC
LIMIT 10
"""

top_pincode_hotspots = """
SELECT entity_name,
       SUM(amount) AS total_amount
FROM "top_raw_data"
WHERE level='Pincode'
GROUP BY entity_name
ORDER BY total_amount DESC
LIMIT 10
"""

# =========================================================
# CASE 7 USER GROWTH
# =========================================================

user_growth_trend = """
SELECT year,
       SUM(registered_users) AS total_users
FROM "map_raw_data"
WHERE registered_users IS NOT NULL
GROUP BY year
ORDER BY year
"""

user_open_trend = """
SELECT year,
       SUM(app_opens) AS total_opens
FROM "map_raw_data"
WHERE app_opens IS NOT NULL
GROUP BY year
ORDER BY year
"""

top_engaged_states = """
SELECT state,
       SUM(app_opens) AS total_opens
FROM "map_raw_data"
WHERE app_opens IS NOT NULL
GROUP BY state
ORDER BY total_opens DESC
LIMIT 10
"""