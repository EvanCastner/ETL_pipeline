# pipeline.py
# This file is responsible for running the entire pipeline

import json
import os
import openpyxl

from config import (INPUT_FOLDER, OUTPUT_PATH, SHEET_NAME, DB_PATH)
from parser import ingest_data
from loaders import insert_yard_amounts
from validators.file_validator import validate_and_log

def run_pipeline():
    try:
        # Find the file and load it into the parser
        files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(('.xlsx', '.xls', '.xlsm', '.csv'))]

        if not files: 
            print("No files found in the input folder.")
            return

        for file in files:
            print(f"Processing file: {file}")
            file_path = os.path.join(INPUT_FOLDER, file)
            # Validate that the file is the valid template format
            if not validate_and_log(file_path):
                continue
            # Load the validated workbook
            wb = openpyxl.load_workbook(file_path, data_only=True)
            ws = wb[SHEET_NAME]
            records = ingest_data(ws)

            # Load data into a JSON file for easy access and debugging
            with open(OUTPUT_PATH, 'w') as f:
                json.dump(records, f, indent=4, default=str)

            # Call the function to insert the yard amounts into the database
            insert_yard_amounts(records)
            # Print a message to show that the data ingestion is complete
            print(f"Processed: {file}")

            print("Pipeline complete.")
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"An error occurred: {e}")

# Run the pipeline
if __name__ == "__main__":
    run_pipeline()
