# file_validator.py
# Validates that an input file matches the expected template before parsing
# If validation fails the file is logged and skipped rather than crashing

import openpyxl
import json
import os
from datetime import datetime

EXPECTED_SHEETS = ['0-Batch Size + Value ', '2-Agg Blend', '3-Design 🧹']
MAIN_SECTION_COLOR = 'FF0000FF'
VALIDATION_LOG = 'logs/validation_log.json'

def validate_file(filepath):
    """
    Validates that an Excel file matches the expected template.
    Returns a dict with 'valid' bool, 'file' name, and 'errors' list.
    """
    filename = os.path.basename(filepath)
    errors = []

    # Try to open the file
    try:
        wb = openpyxl.load_workbook(filepath, data_only=True)
    except Exception as e:
        return {
            'valid': False,
            'file': filename,
            'errors': [f'Could not open file: {str(e)}']
        }
    # Check that expected sheets exist
    for sheet in EXPECTED_SHEETS:
        if sheet not in wb.sheetnames:
            errors.append(f'Missing expected sheet: {sheet}')
    
    # If sheets are missing then stop here
    if errors:
        return {
            'valid': False,
            'file': filename,
            'errors': errors
        }
    
    # Check structure of sheet 3
    ws = wb['3-Design 🧹']

    # Check for the blue banner at row 16
    c16 = ws.cell(row=16, column=3)
    c16_fill = c16.fill.fgColor.rgb if c16.fill and c16.fill.fgColor and c16.fill.fgColor.type == 'rgb' else None
    if c16_fill != MAIN_SECTION_COLOR:
        errors.append(f'Expected blue banner at row 16, found fill: {c16_fill}')

    # Check mix ids exist at row 16 column E - I
    mix_ids = [ws.cell(row=16, column=col).value for col in range(5, 10)]
    if all(m is None for m in mix_ids):
        errors.append(f'No mix IDs found at row 16, columns E-I')
    
    return {
        'valid': len(errors) == 0,
        'file': filename,
        'errors': errors
    }

def log_validation(result):
    """
    Appends a validation result to the log file with a timestamp.
    """
    # Log the time and date of the error
    result['timestamp'] = datetime.now().isoformat()

    # Load the existing log if it exists
    if os.path.exists(VALIDATION_LOG):
        with open(VALIDATION_LOG, 'r') as f:
            log_data = json.load(f)
    else:
        log_data = []

    # Append the new result to the log
    log_data.append(result)

    # Write the updated log back to the file
    with open(VALIDATION_LOG, 'w') as f:
        json.dump(log_data, f, indent=2)
    
def validate_and_log(filepath):
    """
    Validates a file and logs the result.
    Returns True if valid, False if not.
    """
    result = validate_file(filepath)
    log_validation(result)
    
    if not result['valid']:
        print(f"Skipping {result['file']}: {result['errors']}")
        return False
    
    print(f"Validated: {result['file']}")
    return True

if __name__ == "__main__":
    test_files = 'data/input/Representative Mix Design Spreadsheet.xlsm'
    validate_and_log(test_files)