import argparse, pandas as pd

def sync_new_employees():
    df = pd.read_csv("data/samples/employees.csv")
    print("Synced", len(df), "employees from sheet.")
    # Add logic to create accounts, send welcome kit

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sync", action="store_true")
    args = parser.parse_args()
    if args.sync:
        sync_new_employees()
