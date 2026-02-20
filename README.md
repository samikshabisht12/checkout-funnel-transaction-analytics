# Checkout Funnel & Transaction Reliability Analytics

## Project Objective
To analyze real-world e-commerce transaction data and evaluate order lifecycle reliability, payment performance, and cancellation trends.

---

## Dataset Used
Brazilian E-Commerce Public Dataset by Olist (Kaggle)

Files used:
- olist_orders_dataset.csv
- olist_order_payments_dataset.csv

---

## Analysis Performed
1. Order lifecycle funnel analysis
2. Cancellation rate measurement
3. Payment method reliability comparison
4. Time-based cancellation anomaly detection

---

## Key Insights

### Insight 1 – Order Funnel Reliability
Out of all transactions, ~97% of orders are successfully delivered, indicating strong overall transaction reliability. However, ~0.63% of orders are canceled before completion, representing potential revenue leakage and opportunity for checkout optimization.

### Insight 2 – Payment Method Reliability

Voucher-based transactions show the highest cancellation rate (~1.99%), significantly above the platform average (~0.63%). In contrast, debit card and boleto payments demonstrate lower cancellation rates (~0.45–0.48%).

This suggests that voucher-based payments may involve additional processing friction or delayed confirmation cycles, increasing the likelihood of order abandonment or cancellation.

### Insight 3 – Peak Hour Cancellation Spike

Cancellation rate peaks at 6 AM (~1.39%), which is more than double the platform average (~0.63%). This indicates potential time-based transaction friction, possibly due to system load variations, payment gateway latency, or user abandonment patterns during early-hour activity.

Monitoring and alerting mechanisms during high-risk time windows could help improve transaction reliability and reduce avoidable cancellations.

--> Root Cause Attribution – Peak Hour Breakdown

Further breakdown of transactions during the peak cancellation hour (6 AM) reveals that:

1. Boleto transactions show the highest cancellation rate (~1.66%)

2. Credit card transactions also exhibit elevated cancellation (~1.37%)

Both values are more than double the overall platform baseline (~0.63%).

This indicates that peak-hour reliability issues are likely payment-channel specific rather than system-wide. Targeted routing optimization, retry logic, or load balancing strategies for boleto and credit card transactions during early-hour traffic may reduce anomaly spikes more effectively than generic system changes.

### Insight 4 – Revenue Impact of Cancellations

Canceled transactions account for approximately 0.89% of total platform revenue, translating to a measurable financial impact (~143K in revenue loss).

Although overall cancellation rate is low (~0.63%), the associated revenue leakage highlights the importance of proactive transaction monitoring and optimization strategies. Even marginal improvements in checkout reliability could directly contribute to revenue recovery at scale.

### Insight 5 – Simulated A/B Experiment for Checkout Optimization

A simulated A/B experiment was conducted using the observed baseline cancellation rate (~0.63%).

Version A (Current Checkout): ~0.60% cancellation

Version B (Optimized Checkout – 20% reduction assumption): ~0.46% cancellation

Although Version B demonstrated a lower cancellation rate, the statistical test (p ≈ 0.33) indicates that the improvement is not statistically significant at the current sample size.

This highlights an important product engineering principle:
Observed improvements must be validated with sufficient traffic volume and statistical power before rollout decisions are made.

At scale, even small reductions in cancellation rate could translate into meaningful revenue recovery.

## Optimization Recommendations

1. Implement payment routing optimization for high-cancellation payment types (e.g., vouchers).

2. Monitor peak-hour transaction reliability using anomaly detection alerts.

3. Introduce retry mechanisms for failed transactions during high-risk time windows.

4. Improve checkout UX for payment methods with elevated cancellation rates.

## Visual Analysis

The following visualizations support anomaly detection and transaction reliability monitoring.

### 1. Order Funnel Overview
![Order Funnel](funnel.png)

This chart illustrates the distribution of order statuses, highlighting the overall delivery success rate and cancellation proportion.

### 2. Cancellation Rate by Payment Type
![Payment Cancellation](payment_cancel.png)

This visualization identifies high-risk payment channels, supporting targeted optimization strategies.

### 3. Hourly Cancellation Trend
![Hourly Trend](hourly_trend.png)

This trend analysis helps detect time-based anomaly spikes and operational risk windows.

## Monitoring Framework Simulation

This project simulates a lightweight transaction reliability monitoring framework similar to large-scale payment infrastructure systems. The framework continuously evaluates:

1. Checkout funnel health

2. Payment method risk profiling

3. Time-based anomaly detection

4. Revenue leakage tracking

Such monitoring systems are critical in high-volume transaction environments to ensure reliability, optimize conversion rates, and prevent financial loss at scale.

## Experimentation Capability

The framework supports rapid experimentation by enabling A/B testing simulations to evaluate checkout improvements before deployment. This ensures optimization decisions are backed by statistical validation rather than observational trends.

Such monitoring systems are critical in high-volume transaction environments to ensure reliability, optimize conversion rates, and prevent financial loss at scale
