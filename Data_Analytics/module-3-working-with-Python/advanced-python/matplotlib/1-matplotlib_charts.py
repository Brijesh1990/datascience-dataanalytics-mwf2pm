import matplotlib.pyplot as plt 
import pandas as pd
# create a dataframes using pandas to plot data on chart
data={
    "food":["flower","paneer tika","palak paneer","mix veg"],
    "wastage":[40,50,70,120]
}

# create a dataframes 
df=pd.DataFrame(data)
print(df)

# matplotlib provides graph | pie chart | line chart | bar chart etc
# create a basic wireframe of chart
# plt.figure(figsize=(5,5))

# create data in bar chart
# plt.figure(figsize=(6,4))
# plt.bar(df["wastage"], df["food"], color='red')
# plt.xlabel("wastage")
# plt.ylabel("food")

# create data in line chart 
# plt.plot(df["wastage"], df["food"], marker='o',  color='green')
# plt.xlabel("wastage")
# plt.ylabel("food")
# # plt.grid(True)
# plt.grid(False)

# create data in pie chart
plt.figure(figsize=(6,6))
plt.title="food wastage management systems"
plt.pie(
    
    df["wastage"], 
    labels=df["food"], 
    autopct="%1.1f%%", 
    startangle=90  
    
)
# show the chart
plt.show()
