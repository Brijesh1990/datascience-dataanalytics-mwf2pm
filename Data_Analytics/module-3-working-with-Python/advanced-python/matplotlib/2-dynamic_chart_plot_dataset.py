import matplotlib.pyplot as plt 
import pandas as pd 
from matplotlib.animation import FuncAnimation 
import random
# create a dataframes using pandas to plot data on chart
data={
    "food":["flower","paneer tika","palak paneer","mix veg"],
    "wastage":[40,50,70,120]
}

# create a dataframes or data set of food 
df=pd.DataFrame(data)
print(df)

# create a figure
ax=plt.figure(figsize=(7,7))
# create a function for update chart
def update(frame):
    # clear old chart
    ax.clear()
    # generate a new dynamic random new values in chart
    df["wastage"]=[
        
        random.randint(0,20),
        random.randint(0,30),
        random.randint(0,10),
        random.randint(0,40)
    ]
    
    # create a chart
    plt.pie(
    df["wastage"],
    labels=df["food"], 
    autopct="%1.1f%%", 
    startangle=90 
    )

# set title 
ax.suptitle("canteen management systems")

# applied the animations
ani=FuncAnimation(
    
    ax, 
    update, 
    interval=2000
)

plt.show()