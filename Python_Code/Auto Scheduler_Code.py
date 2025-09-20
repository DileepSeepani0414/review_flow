import time
import pandas as pd
import pyodbc
import hashlib
import subprocess
import os
import win32com.client

#Excel file location
EXCEL_FILE = r"C:\Users\Dileep Seepani\OneDrive\Review_Flow.xlsx"

#Sync time in secs
CHECK_INTERVAL = 5

def wait_for_sync(file_path):
    """Wait until OneDrive finishes syncing the Excel file."""
    print(f"Waiting for '{file_path}' to sync...")

    while True:
        # Check if file exists
        if not os.path.exists(file_path):
            print("File not found. Waiting...")
            time.sleep(CHECK_INTERVAL)
            continue

        # Get file size
        size1 = os.path.getsize(file_path)
        time.sleep(2)  # Wait a short time
        size2 = os.path.getsize(file_path)

        # If size hasn't changed, we assume sync is done
        if size1 == size2 and size1 > 0:
            print("File is synced and ready!")
            break
        else:
            print("File is still updating...")
            time.sleep(CHECK_INTERVAL)

def open_excel(file_path):
    """Open Excel invisibly using COM automation."""
    print(f"Opening Excel (hidden): {file_path}")
    excel = win32com.client.Dispatch("Excel.Application")
    excel.Visible = False  # 👈 hides Excel window
    workbook = excel.Workbooks.Open(file_path)
    return excel, workbook

def close_excel():
    """Close Excel application."""
    print("Closing Excel...")
    os.system("taskkill /f /im excel.exe")

# Main process
if __name__ == "__main__":
    wait_for_sync(EXCEL_FILE)  # Wait until MS Forms sync completes
    open_excel(EXCEL_FILE)     # Open Excel
    time.sleep(10)             # Keep open for 10 seconds (you can adjust this)
    close_excel()              # Close Excel

# CONFIGURATION
EXCEL_FILE = r"C:\Users\Dileep Seepani\OneDrive\Review_Flow.xlsx"  # Path to MS Forms Excel file
SHEET_NAME = "Sheet1"                 # Sheet name from Forms Excel
TABLE_NAME = "dbo.reviews"                    # SQL Server table name
SERVER = r"localhost\SQLEXPRESS"                # SQL Server Express instance
DATABASE = "review_flow"

# Columns used for duplicate detection
DUPLICATE_CHECK_COLUMNS = ["user_name", "product_name", "comment", "rating"]

# Sync interval in seconds
CHECK_INTERVAL = 10  # change if needed

# CONNECT TO SQL SERVER
def get_connection():
    conn_str = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SERVER};DATABASE={DATABASE};Trusted_Connection=yes;"
    return pyodbc.connect(conn_str)

# GENERATE UNIQUE HASH
def generate_key(row):
    combined = "_".join(str(row[col]) for col in DUPLICATE_CHECK_COLUMNS)
    return hashlib.md5(combined.encode()).hexdigest()

# GET EXISTING KEYS
def get_existing_keys():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT unique_hash FROM {TABLE_NAME}")
    keys = {str(row[0]) for row in cursor.fetchall()}
    conn.close()
    return keys

# INSERT NEW ROWS
def insert_new_rows(new_data):
    conn = get_connection()
    cursor = conn.cursor()
    for _, row in new_data.iterrows():
        unique_hash = generate_key(row)
        cursor.execute(f"""
            INSERT INTO {TABLE_NAME} (user_name, product_name, rating, comment, date, city, postal_code, unique_hash) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, row['user_name'], row['product_name'], row['rating'], row['comment'], row['date'], row['city'], row['postal_code'], unique_hash)
    conn.commit()
    conn.close()
    print(f"Inserted {len(new_data)} new rows into database.")

# MAIN LOOP
def sync_excel_to_sql():
    while True:
        try:
            if not os.path.exists(EXCEL_FILE):
                print(f"File not found: {EXCEL_FILE}")
                time.sleep(CHECK_INTERVAL)
                continue

            df = pd.read_excel(EXCEL_FILE, sheet_name=SHEET_NAME)

            # Validate required columns
            for col in DUPLICATE_CHECK_COLUMNS:
                if col not in df.columns:
                    print(f"Column '{col}' not found in Excel.")
                    time.sleep(CHECK_INTERVAL)
                    continue

            df["unique_hash"] = df.apply(generate_key, axis=1)
            existing_keys = get_existing_keys()
            new_data = df[~df["unique_hash"].isin(existing_keys)]

            if not new_data.empty:
                insert_new_rows(new_data)
            else:
                print("No new rows found.")

        except Exception as e:
            print(f"Error: {e}")

        time.sleep(CHECK_INTERVAL)

# RUN
if __name__ == "__main__":
    print(f"Continuous sync started... Checking every {CHECK_INTERVAL} seconds.")
    sync_excel_to_sql()