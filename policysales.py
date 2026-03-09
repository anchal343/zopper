import pandas as pd
import numpy as np

customers = 1000000

dates = pd.date_range(start='2024-01-01', end='2024-12-31')

purchase_dates = np.random.choice(dates, customers)

tenure = np.random.choice(
    [1,2,3,4],
    customers,
    p=[0.2,0.3,0.4,0.1]
)

df = pd.DataFrame({
    "Customer_ID": range(1, customers+1),
    "Vehicle_ID": range(1, customers+1),
    "Vehicle_Value": 100000,
    "Policy_Purchase_Date": purchase_dates,
    "Policy_Tenure": tenure
})

df["Premium"] = df["Policy_Tenure"] * 100

df["Policy_Start_Date"] = df["Policy_Purchase_Date"] + pd.Timedelta(days=365)

df["Policy_End_Date"] = df["Policy_Start_Date"] + pd.to_timedelta(df["Policy_Tenure"]*365, unit='D')

df.to_csv("policy_sales.csv", index=False)


claims = df[df["Policy_Purchase_Date"].dt.day.isin([7,14,21,28])]

claims = claims.sample(frac=0.30)

claims_data = pd.DataFrame({
    "Claim_ID": range(1, len(claims)+1),
    "Customer_ID": claims["Customer_ID"],
    "Vehicle_ID": claims["Vehicle_ID"],
    "Claim_Amount": 10000,
    "Claim_Date": claims["Policy_Start_Date"],
    "Claim_Type": 1
})



four_year = df[df["Policy_Tenure"]==4]

claims_2026 = four_year.sample(frac=0.10)

dates_2026 = pd.date_range('2026-01-01','2026-02-28')

claims_2026_data = pd.DataFrame({
    "Claim_ID": range(len(claims_data)+1, len(claims_data)+len(claims_2026)+1),
    "Customer_ID": claims_2026["Customer_ID"],
    "Vehicle_ID": claims_2026["Vehicle_ID"],
    "Claim_Amount": 10000,
    "Claim_Date": np.random.choice(dates_2026, len(claims_2026)),
    "Claim_Type": 2
})



claims_final = pd.concat([claims_data, claims_2026_data])

claims_final.to_csv("claims_data.csv", index=False)