# create a graph to provides relationship b/w total bill & tip    
import seaborn as sns
import matplotlib.pyplot as plt 

tips=sns.load_dataset("tips")
sns.boxplot(x="day", y="total_bill", data=tips)
# show bar plot
plt.show() 