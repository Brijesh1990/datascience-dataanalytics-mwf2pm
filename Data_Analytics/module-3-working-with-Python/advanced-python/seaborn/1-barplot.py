# barplot is used to display a data of two numerical variables
# barplot is used to provides reslationship b/w two numerical variables 
# barplot is identifing patterns or co-relations b/w two numerical variables 


# create a graph to provides relationship b/w total bill & tip    
import seaborn as sns
import matplotlib.pyplot as plt 

tips=sns.load_dataset("tips")
sns.barplot(x="total_bill", y="tip", data=tips)
# show bar plot
plt.show() 