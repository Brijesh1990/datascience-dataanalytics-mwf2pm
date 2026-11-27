# scaterplot is used to display or a data of two numerical variables
# scaterplot is used to provides relationship b/w   two numerical variables   
# scaterplot is identifing patterns or co-relations b/w two numerical variables 

import seaborn as sns
import matplotlib.pyplot as plt 
tips=sns.load_dataset("tips")
sns.scatterplot(x="total_bill", y="tip", hue="day", data=tips)

# show bar plot
plt.show() 