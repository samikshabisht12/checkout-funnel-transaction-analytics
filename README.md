# Checkout Funnel and Transaction Reliability Analytics

## Project Objective
The objective of this project is to analyze real-world e-commerce transaction data to evaluate order lifecycle reliability, payment performance, and cancellation trends.

## Dataset Information
This analysis utilizes the Brazilian E-Commerce Public Dataset provided by Olist. The specific files utilized in this project are:
- `olist_orders_dataset.csv`
- `olist_order_payments_dataset.csv`

## Analysis Performed
1. Order Lifecycle Funnel Analysis
2. Cancellation Rate Measurement
3. Payment Method Reliability Comparison
4. Time-Based Cancellation Anomaly Detection

## Key Insights

### Insight 1: Order Funnel Reliability
An analysis of the transaction data reveals that approximately 97% of orders are successfully delivered, indicating strong overall transaction reliability. However, approximately 0.63% of orders are canceled prior to completion, representing a potential revenue leakage and an opportunity for checkout optimization.

### Insight 2: Payment Method Reliability
Voucher-based transactions demonstrate the highest cancellation rate (approximately 1.99%), which is significantly above the platform average (0.63%). Conversely, debit card and boleto payments exhibit lower cancellation rates (0.45% to 0.48%). This discrepancy suggests that voucher-based payments may involve additional processing friction or delayed confirmation cycles, increasing the likelihood of order abandonment or cancellation.

### Insight 3: Peak Hour Cancellation Spike
The cancellation rate reaches a peak at 6:00 AM (approximately 1.39%), more than double the platform average. This indicates potential time-based transaction friction, possibly due to system load variations, payment gateway latency, or user abandonment patterns during early-hour activity. Monitoring and alerting mechanisms during high-risk time windows could help improve transaction reliability and mitigate avoidable cancellations.

#### Root Cause Attribution: Peak Hour Breakdown
A granular examination of transactions during the peak cancellation hour (6:00 AM) reveals the following:
- Boleto transactions exhibit the highest cancellation rate (approximately 1.66%).
- Credit card transactions also show an elevated cancellation rate (approximately 1.37%).

Both metrics are significantly above the overall platform baseline. This indicates that peak-hour reliability issues are likely specific to certain payment channels rather than system-wide. Implementing targeted routing optimization, retry logic, or load balancing strategies for boleto and credit card transactions during early-hour traffic may reduce anomaly spikes more effectively than generic system modifications.

### Insight 4: Revenue Impact of Cancellations
Canceled transactions account for approximately 0.89% of total platform revenue, resulting in a measurable financial impact. While the overall cancellation rate is relatively low, the associated revenue leakage underscores the necessity of proactive transaction monitoring and optimization strategies. Marginal improvements in checkout reliability could directly contribute to substantial revenue recovery.

### Insight 5: Simulated A/B Experiment for Checkout Optimization
A simulated A/B experiment was conducted using the observed baseline cancellation rate (0.63%).
- Version A (Current Checkout): Approximately 0.60% cancellation rate.
- Version B (Optimized Checkout, assuming a 20% reduction): Approximately 0.46% cancellation rate.

Although Version B demonstrated a reduced cancellation rate, the statistical test (p-value approximately 0.33) indicates that the improvement is not statistically significant at the current sample size. This observation emphasizes a critical product engineering principle: observed improvements must be validated with sufficient traffic volume and statistical power before finalizing rollout decisions.

## Optimization Recommendations
1. Implement payment routing optimization for high-cancellation payment types, such as vouchers.
2. Monitor peak-hour transaction reliability utilizing anomaly detection alerts.
3. Introduce automated retry mechanisms for failed transactions during identified high-risk time windows.
4. Enhance the checkout user experience for payment methods with elevated cancellation rates.

## Visual Analysis
The following visualizations have been generated to support anomaly detection and monitor transaction reliability. All plots are automatically output to the `plots/` directory during execution.

### 1. Order Status Distribution
- **Question Addressed**: What is the overall delivery success rate versus the proportion of canceled orders in the checkout lifecycle?
- **File Reference**: `plots/funnel.png`
- **Description**: This chart illustrates the distribution of order statuses, highlighting the overall delivery success rate and the proportion of canceled orders.

### 2. Cancellation Rate by Payment Type
- **Question Addressed**: Which payment channels exhibit the highest risk or cancellation rate during the checkout process?
- **File Reference**: `plots/payment_cancel.png`
- **Description**: This visualization identifies high-risk payment channels, supporting targeted optimization and routing strategies.

### 3. Hourly Cancellation Trend
- **Question Addressed**: Are there specific times of day when transaction anomalies or cancellation rates peak?
- **File Reference**: `plots/hourly_trend.png`
- **Description**: This trend analysis facilitates the detection of time-based anomaly spikes and operational risk windows throughout the day.

## Monitoring Framework Simulation
This project simulates a lightweight transaction reliability monitoring framework similar to those employed in large-scale payment infrastructure systems. The framework continuously evaluates:
1. Checkout funnel health
2. Payment method risk profiling
3. Time-based anomaly detection
4. Revenue leakage tracking

Such monitoring systems are critical in high-volume transaction environments to ensure reliability, optimize conversion rates, and prevent financial loss at scale.

## Experimentation Capability
The framework supports rapid experimentation by enabling A/B testing simulations to evaluate checkout improvements before deployment. This ensures that optimization decisions are backed by statistical validation rather than relying solely on observational trends.
