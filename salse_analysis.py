
import pandas as pd


df = pd.read_csv("C:/Users/Admin/Desktop/Internship program/Week-3/sales_data.csv")

print("=" * 50)
print("Original Dataset")
print("=" * 50)
print(df)


print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


df["Quantity"] = df["Quantity"].fillna(0)


df["Total_Sales"] = df["Total_Sales"].fillna(
    df["Quantity"] * df["Price"]
)


df = df.drop_duplicates()

print("\nCleaned Dataset")
print(df)

total_revenue = df["Total_Sales"].sum()


total_quantity = df["Quantity"].sum()


average_sale = df["Total_Sales"].mean()


product_sales = df.groupby("Product")["Total_Sales"].sum()

best_product = product_sales.idxmax()


highest_revenue = product_sales.max()


print("\n" + "=" * 50)
print("SALES REPORT")
print("=" * 50)

print(f"Total Revenue      : ₹{total_revenue:,.2f}")
print(f"Total Quantity     : {total_quantity}")
print(f"Average Sale       : ₹{average_sale:,.2f}")

print("\nRevenue by Product")
print(product_sales)

print(f"\nBest Selling Product : {best_product}")
print(f"Highest Revenue      : ₹{highest_revenue:,.2f}")

print("\nProject Completed Successfully!")