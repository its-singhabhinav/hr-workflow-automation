import argparse, pandas as pd

def generate_payroll(month):
    df = pd.read_csv("data/samples/payroll_base.csv")
    report = df.groupby("department")[["base_salary","overtime","deductions"]].sum()
    report["net_pay"] = report.base_salary + report.overtime - report.deductions
    out = f"data/samples/payroll_report_{month}.csv"
    report.to_csv(out)
    print("Payroll report written to", out)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--month", required=True)
    args = parser.parse_args()
    generate_payroll(args.month)
