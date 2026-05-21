import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle("Different Graph Types with Matplotlib", fontsize=16, fontweight="bold")

# --- 1. Line Chart ---
ax = axes[0, 0]
x = np.linspace(0, 2 * np.pi, 200)
ax.plot(x, np.sin(x), label="sin(x)", color="royalblue")
ax.plot(x, np.cos(x), label="cos(x)", color="tomato", linestyle="--")
ax.set_title("Line Chart")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
ax.grid(True, linestyle=":", alpha=0.6)

# --- 2. Bar Chart ---
ax = axes[0, 1]
categories = ["Mon", "Tue", "Wed", "Thu", "Fri"]
sales = [320, 450, 390, 520, 610]
bars = ax.bar(categories, sales, color=plt.cm.Paired.colors[:5], edgecolor="black", linewidth=0.7)
ax.bar_label(bars, padding=3, fontsize=9)
ax.set_title("Bar Chart")
ax.set_xlabel("Day")
ax.set_ylabel("Sales")
ax.set_ylim(0, 700)

# --- 3. Pie Chart ---
ax = axes[0, 2]
labels = ["Python", "JavaScript", "Java", "C++", "Others"]
sizes = [35, 25, 15, 15, 10]
explode = (0.05, 0.05, 0.05, 0.05, 0.05)
ax.pie(sizes, labels=labels, explode=explode, autopct="%1.1f%%",
       startangle=140, colors=plt.cm.Set3.colors[:5])
ax.set_title("Pie Chart")

# --- 4. Scatter Plot ---
ax = axes[1, 0]
np.random.seed(42)
x = np.random.randn(150)
y = 1.5 * x + np.random.randn(150) * 0.8
scatter = ax.scatter(x, y, c=y, cmap="viridis", alpha=0.75, edgecolors="white", linewidths=0.4)
fig.colorbar(scatter, ax=ax, label="y value")
ax.set_title("Scatter Plot")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.grid(True, linestyle=":", alpha=0.5)

# --- 5. Histogram ---
ax = axes[1, 1]
data = np.random.normal(loc=50, scale=10, size=1000)
ax.hist(data, bins=30, color="mediumseagreen", edgecolor="white", linewidth=0.5)
ax.axvline(data.mean(), color="red", linestyle="--", linewidth=1.5, label=f"Mean: {data.mean():.1f}")
ax.set_title("Histogram")
ax.set_xlabel("Value")
ax.set_ylabel("Frequency")
ax.legend()
ax.grid(True, axis="y", linestyle=":", alpha=0.6)

# --- 6. Area Chart ---
ax = axes[1, 2]
x = np.linspace(0, 10, 300)
y1 = np.sin(x) + 2
y2 = np.cos(x) + 2
ax.fill_between(x, y1, alpha=0.5, color="cornflowerblue", label="sin(x)+2")
ax.fill_between(x, y2, alpha=0.5, color="salmon", label="cos(x)+2")
ax.set_title("Area Chart")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
ax.grid(True, linestyle=":", alpha=0.5)

plt.tight_layout()
plt.savefig("./graphs.png", dpi=150, bbox_inches="tight")
plt.show()
print("Saved as graphs.png")
