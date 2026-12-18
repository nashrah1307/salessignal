import os, pandas as pd
from sqlalchemy import create_engine, text

local = create_engine(os.environ["LOCAL_URL"])
cloud = create_engine(os.environ["CLOUD_URL"])

for t in ["deals_features", "segment_benchmarks"]:
    df = pd.read_sql(f"SELECT * FROM {t}", local)
    df.to_sql(t, cloud, if_exists="replace", index=False, chunksize=1000, method="multi")
    print(t, len(df), "rows copied")

with cloud.begin() as c:
    c.execute(text("CREATE INDEX IF NOT EXISTS idx_df_deal ON deals_features(deal_id)"))
