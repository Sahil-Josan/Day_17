import pandas as pd

df = pd.read_csv(r"E:\Data Analytics work\VS code work\day17\meetmux_transactions.csv")
df['PurchaseDate'] = pd.to_datetime(df['PurchaseDate'])

latest = df['PurchaseDate'].max() + pd.Timedelta(days=1)

rfm = df.groupby('CustomerID').agg({
    'PurchaseDate': lambda x: (latest - x.max()).days,  # Recency
    'CustomerID': 'count',                              # Frequency
    'TransactionAmount': 'sum'                # Monetary
})

rfm.columns = ['Recency', 'Frequency', 'Monetary']

rfm['R'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1], duplicates='drop').astype(int)
rfm['F'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5]).astype(int)
rfm['M'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5]).astype(int)

rfm['RFM'] = rfm['R'].astype(str) + rfm['F'].astype(str) + rfm['M'].astype(str)

summary = rfm.groupby('RFM')['Monetary'].mean().sort_values(ascending=False)


print(rfm.head())

print(summary)

champions = rfm[(rfm['R']>=4) & (rfm['F']>=4) & (rfm['M']>=4)]
at_risk = rfm[(rfm['R']<=2) & (rfm['F']<=2) & (rfm['M']<=2)]

print("\n--- Champions ---")
print(champions)

print("\n--- At-Risk ---")
print(at_risk)

#Champions should be targeted with exclusive offers, rewards, and
#early access to retain and upsell them, while At-Risk customers 
#should receive discounts and re-engagement messages to bring 
# them back and prevent churn.