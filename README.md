# ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that ingests data from templated Excel files, parses complex multi-section spreadsheets dynamically, validates file structure before processing, and loads the data into a structured SQLite database for analysis.

**Status:** In active development.

## How It Works

1. **Validation** — Each incoming file is checked against an expected template (sheet names, key cell positions, identifier presence) before any parsing begins. Files that don't match are logged and skipped rather than crashing the pipeline.

2. **Dynamic Parsing** — Rather than relying on hardcoded row and column numbers, the parser reads cell-level characteristics — fill color, bold formatting, and position — to identify section boundaries, sub-headers, and data rows on the fly. As it moves through the sheet, it tracks the current main section and sub-section, builds a key combining both with the field label, and maps that key to the corresponding row of values.

3. **Loading** — When the data is inserted into the database, the section prefixes are stripped, leaving a clean column name under the appropriate table, with each value linked back to its source mix via a unique identifier.

## Tech Stack

- **Python** — core language for the ingestion and transformation pipeline
- **openpyxl** — cell-level Excel parsing, including fill color, formatting, and merged cell handling
- **SQLite** — relational database for structured storage and querying
- **JSON** — intermediate format for inspecting parsed data before database insertion

### Author - Evan Castner
