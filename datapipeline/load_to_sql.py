from sqlalchemy import create_engine
import pandas as pd

from agg_extraction import get_agg_data
from map_extraction import get_map_data
from top_extraction import get_top_data


DB_URL = "postgresql://vicky:78vW2ZKw780gScApzrn4ByeOeY6qFVbJ@dpg-d7jq01jeo5us738cqkeg-a.singapore-postgres.render.com/phonepay_db"

engine = create_engine(DB_URL)

Agg_raw_data = get_agg_data()
map_raw_data = get_map_data()
top_raw_data = get_top_data()


try:
    Agg_raw_data.columns = Agg_raw_data.columns.str.lower()
    map_raw_data.columns = map_raw_data.columns.str.lower()
    top_raw_data.columns = top_raw_data.columns.str.lower()

    Agg_raw_data.to_sql("Agg_raw_data", engine, if_exists='replace', index=False)
    map_raw_data.to_sql("map_raw_data", engine, if_exists='replace', index=False)
    top_raw_data.to_sql("top_raw_data", engine, if_exists='replace', index=False)

    print("all 3 table Data Inserted successfully")

except Exception as e:
    print(e)