"""
Stationery Shop — Sales Statistics for Prediction
Uses monthly sales data to compute descriptive stats,
trend analysis, and simple next-month prediction.
"""

import statistics
import math

# ──────────────────────────────────────────────
# SAMPLE DATA  (last 12 months of sales in ₹)
# ──────────────────────────────────────────────
monthly_sales = {
    "Jun 2024": 42000,
    "Jul 2024": 38500,
    "Aug 2024": 51000,   # back-to-school spike
    "Sep 2024": 47000,
    "Oct 2024": 43500,
    "Nov 2024": 39000,
    "Dec 2024": 35000,   # holiday dip
    "Jan 2025": 41000,
    "Feb 2025": 44500,
    "Mar 2025": 52000,   # exam season spike
    "Apr 2025": 48000,
    "May 2025": 46500,
}

months = list(monthly_sales.keys())
sales  = list(monthly_sales.values())
n      = len(sales)

print("=" * 55)
print("   STATIONERY SHOP — SALES STATISTICS & PREDICTION")
print("=" * 55)

# ──────────────────────────────────────────────
# 1. DESCRIPTIVE STATISTICS
# ──────────────────────────────────────────────
print("\n📊  DESCRIPTIVE STATISTICS")
print("-" * 40)

mean   = statistics.mean(sales)
median = statistics.median(sales)
mode   = statistics.mode(sales) if len(set(sales)) < n else "No repeating value"
stdev  = statistics.stdev(sales)          # sample std dev
variance = statistics.variance(sales)

sales_sorted = sorted(sales)
q1  = statistics.median(sales_sorted[:n//2])
q3  = statistics.median(sales_sorted[(n+1)//2:])
iqr = q3 - q1

print(f"  Count        : {n} months")
print(f"  Mean (avg)   : ₹{mean:,.0f}")
print(f"  Median       : ₹{median:,.0f}")
print(f"  Mode         : {mode}")
print(f"  Std Deviation: ₹{stdev:,.0f}")
print(f"  Variance     : ₹{variance:,.0f}")
print(f"  Min          : ₹{min(sales):,}  ({months[sales.index(min(sales))]})")
print(f"  Max          : ₹{max(sales):,}  ({months[sales.index(max(sales))]})")
print(f"  Range        : ₹{max(sales) - min(sales):,}")
print(f"  Q1           : ₹{q1:,.0f}")
print(f"  Q3           : ₹{q3:,.0f}")
print(f"  IQR          : ₹{iqr:,.0f}")

# ──────────────────────────────────────────────
# 2. TREND ANALYSIS  (Linear Regression manually)
#    y = a + b*x   where x = month index (1..12)
# ──────────────────────────────────────────────
print("\n📈  TREND ANALYSIS  (Linear Regression)")
print("-" * 40)

x = list(range(1, n + 1))        # [1, 2, 3 … 12]
x_mean = statistics.mean(x)
y_mean = mean

# slope (b) and intercept (a)
numerator   = sum((x[i] - x_mean) * (sales[i] - y_mean) for i in range(n))
denominator = sum((x[i] - x_mean) ** 2               for i in range(n))
b = numerator / denominator
a = y_mean - b * x_mean

print(f"  Regression equation : Sales = {a:,.0f} + {b:,.0f} × month_index")
print(f"  Monthly trend       : ₹{b:+,.0f} per month", end="")
print("  (growing ↑)" if b > 0 else "  (declining ↓)")

# R² (coefficient of determination)
ss_res = sum((sales[i] - (a + b * x[i])) ** 2 for i in range(n))
ss_tot = sum((sales[i] - y_mean)          ** 2 for i in range(n))
r2     = 1 - ss_res / ss_tot
print(f"  R² (fit quality)    : {r2:.4f}  ({r2*100:.1f}% variance explained)")

# ──────────────────────────────────────────────
# 3. MOVING AVERAGE (3-month)
# ──────────────────────────────────────────────
print("\n🔄  3-MONTH MOVING AVERAGE")
print("-" * 40)
print(f"  {'Month':<12} {'Actual':>10} {'3M-Avg':>10}")
print(f"  {'-'*12} {'-'*10} {'-'*10}")
for i in range(n):
    actual = f"₹{sales[i]:,}"
    if i >= 2:
        ma = statistics.mean(sales[i-2:i+1])
        ma_str = f"₹{ma:,.0f}"
    else:
        ma_str = "   —"
    print(f"  {months[i]:<12} {actual:>10} {ma_str:>10}")

# ──────────────────────────────────────────────
# 4. PREDICTION — next 3 months
# ──────────────────────────────────────────────
print("\n🔮  PREDICTION — Next 3 Months")
print("-" * 40)

next_months = ["Jun 2025", "Jul 2025", "Aug 2025"]
for i, month in enumerate(next_months, start=n + 1):
    predicted = a + b * i
    # confidence band  ±1 std dev of residuals
    residuals = [sales[j] - (a + b * x[j]) for j in range(n)]
    res_std   = statistics.stdev(residuals)
    low  = predicted - res_std
    high = predicted + res_std
    print(f"  {month} → ₹{predicted:,.0f}   (range ₹{low:,.0f} – ₹{high:,.0f})")

# ──────────────────────────────────────────────
# 5. OUTLIER DETECTION  (IQR method)
# ──────────────────────────────────────────────
print("\n⚠️   OUTLIER DETECTION  (IQR method)")
print("-" * 40)
lower_fence = q1 - 1.5 * iqr
upper_fence = q3 + 1.5 * iqr
outliers = [(months[i], sales[i]) for i in range(n)
            if sales[i] < lower_fence or sales[i] > upper_fence]
if outliers:
    for m, s in outliers:
        print(f"  ⚡ {m} : ₹{s:,}  ← outlier")
else:
    print("  ✅  No outliers detected in this dataset.")

print("\n" + "=" * 55)
print("  Tip: High months (Aug, Mar) match back-to-school &")
print("  exam seasons — good times to stock up inventory!")
print("=" * 55)
