import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

# SALES DATA ANALYSIS DASHBOARD
print("====== Sales Data Analysis Dashboard ======")
# Creat Dataset 
data = {
    "Oder ID" : [1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,1016,1017,1018,1019,1020],
    "Customer Nmae": ["Anuj","Saurabh","priya","Sunil","Gopal","Priyanka","Slipi","Vidit","Shiva","Pooja","Arjun","Aditi","Ranjna","Neha","Manoj","Vishal","Shivam","Jyoti","Parul","Manmit"],
    "City": ["Delhi","Prayagraj","Banda","Sirsa","Lucknow","Prayagraj","Kanpur","Banaras","Shivpuri","Hamirpur","Phaphamau","Chandigarh","Banaras","Kolkata","Mumbai","Kanpur","Prayagraj","Shivpuri","Kanpur","Lucknow"],
    "Product": ["T-Shirt","Mobile Cover","Jeans","Rosewater","Bodywash","Books","Tops","Jeans","Toys","Keyboard","Nailpaint","T-Shirt","Laptop","Shoes","Watch","Sunscreen","serum","Cream","Tops","Sandal"],
    "Category": ["Fashion","Accessories","Fashion","Beauty Product","Beauty Product","Study Material","Fashion","Fashion","Toy","Electronics","Beauty Product","Fashion","Electronics","Fashion","Fashion","Beauty Product","Beauty Product","Beauty Product","Fashion","Fashion"],
    "Quantity": [2,1,3,1,1,4,2,1,5,1,12,6,1,1,2,1,1,1,3,1],
    "Price": [300,150,879,199,379,575,849,1250,200,699,300,699,75000,2500,1899,539,345,399,655,1500]
}
# CONVERT DICTIONARY TO DATAFRAME 
df = pd.DataFrame(data)

# TOTAL SALES COLUMN
df["Total_Sales"] = df["Quantity"] * df["Price"]

#OVERALL STATICS
print("Total Revenue = ", df["Total_Sales"].sum())
print("Average Revenue = ", df["Total_Sales"].mean())


#CATEGORY-WISE SALES
print(df.columns)
print(df.head())
Category_Sales = (df.groupby("Category")["Total_Sales"].sum())
print("\nCategory-Wise Sales : ")
print(Category_Sales)

#CITY-WISE SALES
City_Sales = (df.groupby("City")["Total_Sales"].sum())
print("\nCity-Wise Sales : ")
print(City_Sales)

#HIGH AND LOW SALES USING NUMPY
Average_Sales = df["Total_Sales"].mean()
df["Sales_Level"] = np.where(df["Total_Sales"]> 
                             Average_Sales, "High","Low")
print("\n=======Updated Data======= ")
print(df)


# SORTING VALUE OF SALE
Sorted_Sales = df.sort_values(by="Total_Sales")
print("\n===SORTED_SALES===")
print(Sorted_Sales)

#GRAPH CATEGORY-WISE SALES
# plt.figure(figsize=(8,5))
# plt.plot(Category_Sales.index, Category_Sales.values,
#          color="blue", marker="o", linewidth=2, markersize=4)
# plt.xlabel("Category")
# plt.ylabel("Sales")
# plt.title("Category_Wise Sales")
# plt.show()

#GRAPH CITY-WISE SALES
plt.figure(figsize=(10,5))
City_Sales.plot(kind='bar')
plt.title("City Wise Sales")
plt.xlabel("City")
plt.ylabel("Sales")
plt.show()



# #Quantity vs Total Sales
plt.figure(figsize=(10,5))
plt.bar(Sorted_Sales["Quantity"],
        Sorted_Sales["Total_Sales"],
        color="green")

plt.title("Quantity vs Total Sales")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")
plt.show()