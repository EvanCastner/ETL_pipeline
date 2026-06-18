import sqlite3

DB_PATH = 'data/output/yard_amounts.db'

def create_tables():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS yard_amounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            mix_id INTEGER NOT NULL,
            holcim_st_genevieve_cement_1L TEXT,
            total_powder INTEGER,
            non_cement_powder_pct REAL,
            design_air_pct REAL,
            design_water INTEGER,
            mbs_57_1 INTEGER,
            mbs_8_0375 INTEGER,
            jefferson_natural_sand INTEGER,
            design_volume_ft3 REAL,
            design_density_lb_ft3 REAL,
            pt_1905 REAL,
            pt_1923 REAL,
            masterair_ae_200 REAL,
            design_mix_cost_usd_yd3 REAL,
            design_mix_cost_change_usd_yd3 REAL,
            FOREIGN KEY (mix_id) REFERENCES mixes(mix_id)
        );
    """)

    conn.commit()
    conn.close()
    print("Tables Created")

create_tables()