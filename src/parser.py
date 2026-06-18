# parser.py
# This file is responsible for parsing the data from the excel file and transforming it into a format
# that can be easily loaded into the database
# It uses the openpyxl library to read the excel file and extract the relevant data. It also handles

from config import (INPUT_FOLDER, SKIP_COLORS)

def ingest_data(ws):
    # Only look at rows where column E has a value
    # Column D = field label, Column E - I = values
    records = {}
    current_section = "unknown"

    # Grab the mix ids directly before looking at E and D
    records['mix_id'] = [ws.cell(row=16, column=col).value for col in range (5, 10)]

    # Iterate throgh the rows starting at row 16
    for row in ws.iter_rows(min_row=16):
        # Skip over any hidden rows
        if ws.row_dimensions[row[0].row].hidden:
            continue
        
        # Row number, value in  column C, value in column E
        row_num = row[0].row
        c_val = row[2].value
        e_val= row[4].value

        # Check the fill color of the cell
        label_cell = row[2] if row[2].value is not None else row[3]
        fill = label_cell.fill.fgColor.rgb if label_cell.fill and label_cell.fill.fgColor and label_cell.fill.fgColor.type == 'rgb' else None
        # If the fill color is 'null' (Grey) or blue - skip over that cell
        if fill is None or fill in SKIP_COLORS:
            if c_val is not None:
                # Remove leading and trailing whitespace, convert to lowercase, and replace spaces with underscores
                current_section = str(c_val).strip().lower().replace(' ', '_')
            continue
        
        # Check if the cell in Column C has a value, if not check column D, and use that as the label
        label = row[2].value if row[2].value is not None else row[3].value
        # Get the values in columns E - I
        values = [cell.value for cell in row[4:9]]
        # Separate the data from the yard amounts section and batch amounts section since some variables have the same label but different values in those sections
        if row_num >= 16 and row_num < 63:
            current_main_section = "yard_amounts"
        elif row_num >= 63:
            current_main_section = "batch_amounts"
        
        # Create a key for the record in the format of main section, section, and label
        key = f"{current_main_section}__{current_section}__{str(label)}"
        records[key] = values

     # Remove any unwanted keys
    remove = [
        "None",
        "1",
        "3",
        "7",
        "28",
        "56",
        "365",
        "448",
        "fl oz/cwt",
        " ",
        "0",
        "mL",
        "inches",
        "%",
        "lb.",
        "lb/ft3",
        "sec.",
        "mm",
        "Pa",
        "Pa-sec",
        "hour",
        "powders,_lb/batch__0",
        "yard_amounts__additive__fl oz/cwt",

    ]
    records = {k: v for k, v in records.items() if k not in remove}
    print("Data ingestion complete.")
    return records
