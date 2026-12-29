import pandas as pd

product = ["laptop", "Mouse", "Keyboard", "chair", "Table", "Monitor", "Desk"]
category = ["Electronics", "Electronics", "Electronics", "Furniture", "Furniture", "Electronics", "Furniture"]
price = [50000, 500, 1000, 3000, 5000, 12000, 7000]
quantity = [5, 20, 10, 8, 4, 6, 3]

sales = pd.DataFrame({
    "product": product,
    "category": category,
    "price": price,
    "quantity": quantity,
})

df = sales.head(5)
df = pd.DataFrame(sales.head())
sales["revenue"] = sales["price"] * sales["quantity"]
total_revenu = sales["revenue"].sum()

higest_revenu = sales["revenue"].max()
highest_index = sales["revenue"].idxmax()



lowest_revenue = sales["revenue"].min()
lowest_index = sales["revenue"].idxmin()

lowest_row = sales.loc[lowest_index]
highest_row = sales.loc[highest_index]

highest_product = highest_row["product"]
highest_revenue = highest_row["revenue"]
lowest_product = lowest_row["product"]

sales.groupby("category")["revenue"].sum().sort_values(ascending=False)

df = sales["revenue"].mean()


print(sales)
print(sales.head(5))
print(sales.shape)
print(total_revenu)
print(higest_revenu)
print(lowest_revenue)
print(highest_index)

print(df)
print("Revenue:", lowest_revenue)

print(sales)
print("Total Revenue:", total_revenu)

print("Highest Revenue Product:", highest_product)
print("Highest Revenue:", highest_revenue)

print("Lowest Revenue Product:", lowest_product)
print("Lowest Revenue:", lowest_revenue)


total_quantity = sales["quantity"].sum()


higest_quantity = sales["quantity"].max()
highest_index = sales["quantity"].idxmax()



lowest_quentity = sales["quantity"].min()
lowest_index = sales["quantity"].idxmin()

lowest_row = sales.loc[lowest_index]
highest_row = sales.loc[highest_index]

highest_product = highest_row["product"]
highest_quantity = highest_row["quantity"]
lowest_product = lowest_row["product"]

df = sales["quantity"].mean()

print(df)
print("quantity:", lowest_quentity)

print(sales)
print("Total Quantity:", total_quantity)

print("Highest Quantity Product:", highest_product)
print("Highest Quantity:", highest_quantity)

print("Lowest Quantity Product:", lowest_product)
print("Lowest Quantity:", lowest_quentity)

total_price = sales["price"].sum()


higest_price = sales["price"].max()
highest_index = sales["price"].idxmax()



lowest_price = sales["price"].min()
lowest_index = sales["price"].idxmin()

lowest_row = sales.loc[lowest_index]
highest_row = sales.loc[highest_index]

highest_product = highest_row["product"]
highest_price = highest_row["price"]
lowest_product = lowest_row["product"]

df = sales["price"].mean()


print(df)
print("price:", lowest_price)

print(sales)
print("Total price:", total_price)

print("Highest price Product:", highest_product)
print("Highest price:", highest_price)

print("Lowest price Product:", lowest_product)
print("Lowest price:", lowest_price)

average_revenue = sales["revenue"].mean()
average_quantity = sales["quantity"].mean()
average_price = sales["price"].mean()

print("average_revenue",average_revenue)
print("average_quantity",average_quantity)
print("average_price",average_price)

condition = sales["price"] > average_price

result = sales[condition]

print("condition",condition)
print("result",result)

condition = sales["price"] < average_price

result = sales[condition]

print("condition",condition)
print("result",result)

condition = sales["revenue"] > average_revenue

result = sales[condition]

print("condition",condition)
print("result",result)

df = sales.sort_values(by="revenue", ascending=False)
print(df)












