import seaborn as sns
import matplotlib.pyplot as plt 

iris=sns.load_dataset("iris")
sns.pairplot(iris, hue="species")


# Display first five rows
print(iris.head())

# Display dataset information
print(iris.info())

# Statistical summary
print(iris.describe())

# Check number of flowers in each species
print(iris["species"].value_counts())

# Check missing values
print(iris.isnull().sum())

# show bar plot
plt.show() 