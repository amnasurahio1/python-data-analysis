import pandas as pd
import matplotlib.pyplot as plt

# ---------------- DATA ----------------
data = {
    "Product": ["Laptop", "Phone", "Headphones", "Mouse", "Keyboard", "Phone", "Laptop", "Mouse"],
    "Price": [800, 500, 50, 20, 30, 500, 800, 20],
    "Quantity": [2, 5, 10, 15, 8, 3, 1, 7],
    "City": ["Karachi", "Lahore", "Karachi", "Islamabad", "Lahore", "Karachi", "Lahore", "Islamabad"]
}

df = pd.DataFrame(data)

# ---------------- FEATURE ENGINEERING ----------------
df["Total_Sales"] = df["Price"] * df["Quantity"]

# ---------------- BUSINESS INSIGHTS ----------------
total_sales = df["Total_Sales"].sum()
product_sales = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
city_sales = df.groupby("City")["Total_Sales"].sum().sort_values(ascending=False)

print("\n📊 ===== BUSINESS REPORT =====")
print("Total Revenue:", total_sales)

print("\n🏆 Top Products:")
print(product_sales)

print("\n🌍 Sales by City:")
print(city_sales)

# ---------------- VISUALIZATION ----------------

plt.figure(figsize=(6,4))
product_sales.plot(kind="bar", color="skyblue")
plt.title("Top Product Sales")
plt.ylabel("Revenue")
plt.xlabel("Product")
plt.tight_layout()
plt.show()

plt.figure(figsize=(5,5))
city_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution by City")
plt.ylabel("")
plt.tight_layout()
plt.show() 