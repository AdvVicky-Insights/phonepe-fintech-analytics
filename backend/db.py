from sqlalchemy import create_engine, text
import pandas as pd

DB_URL = "postgresql://vicky:78vW2ZKw780gScApzrn4ByeOeY6qFVbJ@dpg-d7jq01jeo5us738cqkeg-a.singapore-postgres.render.com/phonepay_db"

engine = create_engine(DB_URL)

def run_query(query):
    try:
        if not isinstance(query, str):
            query = str(query)

        with engine.connect() as conn:
            df = pd.read_sql(text(query), conn)

        return df

    except Exception as e:
        print("DATABASE ERROR =>", e)
        return pd.DataFrame()