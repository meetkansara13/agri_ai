import pandas as pd
import psycopg2
from core.db import get_connection

print("🔄 Starting DB insert...")

df = pd.read_csv("data/crop_yield.csv")
print("✅ CSV Loaded. Total rows:", len(df))

conn = get_connection()
cursor = conn.cursor()

insert_query = """
INSERT INTO crop_data (
    "Crop",
    "Crop_year",
    "Season",
    "State",
    "Area",
    "Production",
    "Annual_Rainfall",
    "Fertilizer",
    "Pesticide",
    "Yield"
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""


for _, row in df.iterrows():
    cursor.execute(insert_query, (
        row["Crop"],
        row["Crop_Year"],
        row["Season"],
        row["State"],
        row["Area"],
        row["Production"],
        row["Annual_Rainfall"],
        row["Fertilizer"],
        row["Pesticide"],
        row["Yield"]
    ))

conn.commit()

print("🎉 Data inserted successfully!")

cursor.close()
conn.close()
