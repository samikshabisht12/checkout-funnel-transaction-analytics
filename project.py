import pandas as pd
# Load datasets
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

# Merge orders and payments
merged = orders.merge(payments, on="order_id")

# Cancellation rate by payment type
cancel_rate_by_payment = merged.groupby("payment_type")["order_status"].apply(
    lambda x: (x == "canceled").mean()
)

print(cancel_rate_by_payment)

# Convert purchase timestamp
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

# Merge payment value to estimate revenue impact
revenue_data = merged.copy()

# Total revenue
total_revenue = revenue_data["payment_value"].sum()

# Revenue lost due to cancellations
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

# Use actual observed cancellation rate
baseline_rate = funnel_percent["canceled"] / 100

# Version A – Current Checkout
A = np.random.binomial(1, baseline_rate, group_size)

# Version B – Improved Checkout (20% reduction in cancellation)
improved_rate = baseline_rate * 0.8
B = np.random.binomial(1, improved_rate, group_size)

# Calculate observed rates
rate_A = A.mean()
rate_B = B.mean()

# Statistical test
t_stat, p_value = stats.ttest_ind(A, B)

print("Version A cancellation rate:", rate_A)
print("Version B cancellation rate:", rate_B)
print("P-value:", p_value)

# ------------------------------
# Peak Hour Root Cause Breakdown
# ------------------------------

print("\n--- Peak Hour Root Cause Breakdown ---")

# Ensure hour column exists in merged dataset
merged["order_purchase_timestamp"] = pd.to_datetime(merged["order_purchase_timestamp"])
merged["hour"] = merged["order_purchase_timestamp"].dt.hour

# Filter only peak hour data
peak_data = merged[merged["hour"] == peak_hour]

# Cancellation rate by payment type during peak hour
peak_payment_cancel = peak_data.groupby("payment_type")["order_status"].apply(
    lambda x: (x == "canceled").mean()
)

print("Cancellation rate by payment type during peak hour:")
print(peak_payment_cancel)

import matplotlib.pyplot as plt

# ------------------------------
# Visualization 1: Order Status Distribution
# ------------------------------

plt.figure()
orders["order_status"].value_counts().plot(kind="bar")
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")
plt.savefig("funnel.png")
plt.close()

# ------------------------------
# Visualization 2: Cancellation Rate by Payment Type
# ------------------------------

plt.figure()
cancel_rate_by_payment.plot(kind="bar")
plt.title("Cancellation Rate by Payment Type")
plt.xlabel("Payment Type")
plt.ylabel("Cancellation Rate")
plt.savefig("payment_cancel.png")
plt.close()

# ------------------------------
# Visualization 3: Hourly Cancellation Trend
# ------------------------------

plt.figure()
hourly_cancel.plot()
plt.title("Hourly Cancellation Rate")
plt.xlabel("Hour of Day")
plt.ylabel("Cancellation Rate")
plt.savefig("hourly_trend.png")
plt.close()