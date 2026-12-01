"""Build data/knots.csv from the KnotInfo database.  Run:  python load_data.py"""
from jonesbounds import DATA_PATH, build_dataset

if __name__ == "__main__":
    df = build_dataset()
    print(f"Saved {len(df)} knots to data/{DATA_PATH.name}")
