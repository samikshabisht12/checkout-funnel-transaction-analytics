import pandas as pd

orders = pd.read_csv("olist_orders_dataset.csv")
payments = pd.read_csv("olist_order_payments_dataset.csv")

print("Orders loaded:", len(orders))
print("Payments loaded:", len(payments))

print("\n--- ORDER STATUS COUNTS ---")
funnel_counts = orders["order_status"].value_counts()
print(funnel_counts)

total_orders = len(orders)  

print("\n--- ORDER STATUS PERCENTAGE ---")
funnel_percent = (funnel_counts / total_orders) * 100
print(funnel_percent)


merged = orders.merge(payments, on="order_id")


cancel_rate_by_payment = merged.groupby("payment_type")["order_status"].apply(
    lambda x: (x == "canceled").mean()
)

print(cancel_rate_by_payment)

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["hour"] = orders["order_purchase_timestamp"].dt.hour

hourly_cancel = orders.groupby("hour")["order_status"].apply(
    lambda x: (x == "canceled").mean()
)

print(hourly_cancel)

peak_hour = hourly_cancel.idxmax()
peak_rate = hourly_cancel.max()

print("Peak cancellation hour:", peak_hour)
print("Rate at peak hour:", peak_rate)

revenue_data = merged.copy()

total_revenue = revenue_data["payment_value"].sum()

canceled_revenue = revenue_data[revenue_data["order_status"] == "canceled"]["payment_value"].sum()

loss_percentage = (canceled_revenue / total_revenue) * 100

print("Total Revenue:", total_revenue)
print("Revenue Lost Due to Cancellations:", canceled_revenue)
print("Revenue Loss Percentage:", loss_percentage)

import numpy as np
from scipy import stats

print("\n--- A/B Testing Simulation ---")

np.random.seed(42)

group_size = 5000

baseline_rate = funnel_percent["canceled"] / 100


A = np.random.binomial(1, baseline_rate, group_size)


improved_rate = baseline_rate * 0.8
B = np.random.binomial(1, improved_rate, group_size)


rate_A = A.mean()
rate_B = B.mean()

# Statistical test
t_stat, p_value = stats.ttest_ind(A, B)

print("Version A cancellation rate:", rate_A)
print("Version B cancellation rate:", rate_B)
print("P-value:", p_value)


print("\n--- Peak Hour Root Cause Breakdown ---")


merged["order_purchase_timestamp"] = pd.to_datetime(merged["order_purchase_timestamp"])
merged["hour"] = merged["order_purchase_timestamp"].dt.hour


peak_data = merged[merged["hour"] == peak_hour]


peak_payment_cancel = peak_data.groupby("payment_type")["order_status"].apply(
    lambda x: (x == "canceled").mean()
)

print("Cancellation rate by payment type during peak hour:")
print(peak_payment_cancel)

import os
import matplotlib.pyplot as plt

os.makedirs("plots", exist_ok=True)

plt.figure()
orders["order_status"].value_counts().plot(kind="bar")
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")
plt.savefig("plots/funnel.png")
plt.close()


plt.figure()
cancel_rate_by_payment.plot(kind="bar")
plt.title("Cancellation Rate by Payment Type")
plt.xlabel("Payment Type")
plt.ylabel("Cancellation Rate")
plt.savefig("plots/payment_cancel.png")
plt.close()



plt.figure()
hourly_cancel.plot()
plt.title("Hourly Cancellation Rate")
plt.xlabel("Hour of Day")
plt.ylabel("Cancellation Rate")
plt.savefig("plots/hourly_trend.png")
plt.close()
