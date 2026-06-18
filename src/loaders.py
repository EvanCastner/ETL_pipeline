# loader.py 
# This file rights to the data base and handles any transformations needed to get the data into the right format for the database. 
# It also handles any data cleaning that needs to be done before loading the data into the database.

import sqlite3
from config import (DB_PATH)

# Function that will grab the data from the yard amounts section only
def insert_yard_amounts(records):
    # Grab the mix ids from the records
    mix_ids = records['mix_id']
    # Connect to the SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect(DB_PATH)
    # Create a cursor object to interact with the database
    cursor = conn.cursor()

    # Iterate over each column from E to I since each of those is a different mix id
    for i, mix_id in enumerate(mix_ids):
        # Message to show mix id is being processed
        print(f"Processing mix id: {mix_id}")
        row = {'mix_id': mix_id}
        # Iterate over the records and grab the ones that are in the yard amounts section
        for key, values in records.items():
            # Grab mix id first since it is in a weird place
            if key == 'mix_id':
                continue
                    
            # Check if the key is in the yard amounts section
            if key.startswith('yard_amounts__'):
                # Create a column name by taking the part of the key after the first two sections and replacing spaces with underscores and converting to lowercase
                col_name = '__'.join(key.split('__')[2:]).strip().lower().replace(' ', '_').replace('/', '_').replace('.', '').replace('#', '').replace(',', '').replace('%', 'pct').replace('&', 'and').replace('-', '_').replace('$', 'usd')
                # Add the value to the row with the column name as the key and the value as the value, if there is no value for that mix id then set it to None
                row[col_name] = values[i] if i < len(values) else None
        # Create the SQL query to insert the data into the database, using the keys of the row as the column names and the values of the row as the values to insert
        columns = ', '.join(row.keys())
        placeholders = ', '.join(['?' for _ in row])
        values = list(row.values())

        cursor.execute(f"INSERT INTO yard_amounts ({columns}) VALUES ({placeholders})", values)

    # Commit the changes and close the connection
    conn.commit()
    conn.close()
    # Print the number of records inserted
    print(cursor.rowcount, "records inserted.")
