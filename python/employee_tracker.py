import pandas as pd

def attrition_summary():
    df = pd.read_csv("data/samples/employees.csv")
    summary = df.groupby("department").status.value_counts().unstack().fillna(0)
    print(summary)

if __name__ == "__main__":
    attrition_summary()
