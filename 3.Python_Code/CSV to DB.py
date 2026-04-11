import pandas as pd
import pyodbc

#Load CSV
file_path = r"C:\Dileep Seepani\Projects\Reviews_Project\1.Dataset From ChatGPT\reviews_dataset.csv"
df = pd.read_csv(file_path)

#Connect to SQL Server
conn = pyodbc.connect(
    r"Driver={ODBC Driver 17 for SQL Server};"
    r"Server=DILEEP_SEEPANI\SQLEXPRESS;"
    r"Database=review_flow;"
    r"Trusted_Connection=yes;"
)
cursor = conn.cursor()

#Insert data row by row
for index, row in df.iterrows():
    cursor.execute("""
        INSERT INTO reviews (
            user_name,
            product_name,
            rating,
            comment,
            [date],
            city,
            postal_code,
            unique_hash
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    row.user_name,
    row.product_name,
    row.rating,
    row.comment,
    row.date,
    row.city,
    row.postal_code,
    row.unique_hash
    )

#Commit and close
conn.commit()
cursor.close()
conn.close()
