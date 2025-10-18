import pandas as pd


fileName = input("Please enter the file name for Automation: ")



data = pd.read_excel(f"data/{fileName}")
data.head(10)


data.dropna(inplace = True)
# print(data.drop_duplicates())
data["Total Price"] = data["Unit Price"]*data["Quantity"]

total_sales = data["Total Price"].sum()

total_profit  = data["Profit"].sum()

print(f"Total sales = {total_sales} and total Profit is {total_profit}")


top_sellingProducts = data.groupby("Product")["Total Price"].sum()
top_sellingProducts = top_sellingProducts.sort_values(ascending=False).astype(int)
top_sellingProducts.head()

Best_Region = data.groupby("Region")["Total Price"].sum()

Best_Region = Best_Region.sort_values(ascending=False).astype(int)
Best_Region.head()

ProductByRegion = data.groupby(["Region", "Product"])["Total Price"].sum()
ProductByRegion 

print(f"Top selling products are \n {top_sellingProducts} and these are the best regions for sales \n {Best_Region}, \n{ProductByRegion } is Products selling in each region")

outputName = fileName.replace("Sales_Data_", "Automated_Report_").replace(".csv",".xlsx")


with pd.ExcelWriter(f"reports/{outputName}") as writer:
    data.to_excel(writer, sheet_name="Cleaned data", index = False)
    top_sellingProducts.to_excel(writer, sheet_name="Top Products")
    Best_Region.to_excel(writer, sheet_name="Best region")
    


print(f"✅ Report generated successfully in 'reports/{outputName}'!")
input("\nPress Enter to exit...")