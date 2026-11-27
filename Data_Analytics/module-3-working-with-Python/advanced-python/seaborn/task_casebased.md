# Python Data Analysis - Case-Based Practical Assignment

## Technologies Allowed

- **Pandas:** Data manipulation, cleaning, filtering, grouping, aggregation, merging, and pivot tables.
- **NumPy:** Numerical operations, arrays, statistical calculations, and mathematical functions.
- **Matplotlib:** Data visualization, subplots, customization, and chart formatting.
- **Seaborn:** Statistical visualization, distribution plots, categorical plots, and correlation heatmaps.

## Important Instructions

1. Use only Pandas, NumPy, Matplotlib, and Seaborn.
2. Do not use machine learning libraries.
3. Do not use SQL or other data analysis libraries.
4. Perform data cleaning and exploratory data analysis (EDA).
5. Every case must include at least five meaningful visualizations.
6. Write observations and business insights based on your analysis.

---

# Case 1: E-Commerce Sales Analysis

## Business Scenario

An e-commerce company wants to understand its sales performance, customer purchasing behavior, product performance, and revenue trends.

## Dataset

Use the `ecommerce_sales.csv` dataset with the following columns:

| Column | Description |
|---|---|
| `Order_ID` | Unique order identifier |
| `Customer_ID` | Customer identifier |
| `Order_Date` | Date of purchase |
| `Product` | Product name |
| `Category` | Product category |
| `Quantity` | Number of products purchased |
| `Unit_Price` | Price per product |
| `Discount` | Discount percentage |
| `Payment_Mode` | Payment method |
| `City` | Customer city |
| `Sales` | Total sales amount |

## Tasks

### Part A: Data Cleaning

1. Load the dataset using Pandas.
2. Identify missing values in each column.
3. Identify and remove duplicate records.
4. Convert `Order_Date` into datetime format.
5. Check for negative quantities and invalid prices.
6. Create a new column named `Final_Sales` after applying discounts.
7. Identify outliers in the `Sales` column using the IQR method.

### Part B: Data Analysis

1. Calculate total revenue and total orders.
2. Find the top five best-selling products by quantity.
3. Identify the top five revenue-generating products.
4. Calculate category-wise revenue.
5. Find the city generating the highest revenue.
6. Calculate average order value (AOV).
7. Identify the most frequently used payment method.
8. Calculate monthly revenue.
9. Find customers with the highest total spending.
10. Calculate the average discount provided in each category.

### Part C: NumPy Tasks

1. Convert the `Sales` column into a NumPy array.
2. Calculate the mean, median, standard deviation, minimum, and maximum sales.
3. Identify sales transactions greater than the average sales.
4. Calculate the 25th, 50th, and 75th percentiles.
5. Normalize sales values using Min-Max normalization.

### Part D: Visualization

Create at least five meaningful visualizations:

1. Monthly revenue trend using a line chart.
2. Category-wise revenue using a bar chart.
3. Top 10 products by revenue using a horizontal bar chart.
4. Sales distribution using a histogram.
5. Payment mode distribution using a pie chart.
6. Correlation heatmap of numerical columns.

## Business Questions

1. Which product category contributes the most revenue?
2. Which city should the company focus on for business expansion?
3. Does a higher discount appear to increase sales?
4. Which month generates the highest revenue?
5. What recommendations would you give to improve sales?

---

# Case 2: Banking Customer Transaction Analysis

## Business Scenario

A bank wants to analyze customer transactions to understand spending patterns, transaction behavior, and account activity.

## Dataset

Use the `bank_transactions.csv` dataset with the following columns:

| Column | Description |
|---|---|
| `Transaction_ID` | Unique transaction ID |
| `Customer_ID` | Customer identifier |
| `Account_Type` | Savings or current |
| `Transaction_Date` | Transaction date |
| `Transaction_Type` | Credit or debit |
| `Amount` | Transaction amount |
| `Branch` | Bank branch |
| `Age` | Customer age |
| `Gender` | Customer gender |
| `Balance` | Account balance |
| `Channel` | ATM, online, mobile, or branch |

## Tasks

### Part A: Data Cleaning

1. Load the dataset and inspect its structure.
2. Identify missing and duplicate records.
3. Convert `Transaction_Date` into datetime format.
4. Check for invalid transaction amounts.
5. Identify unusual account balances.
6. Create an `Age_Group` column using appropriate age categories.
7. Separate credit and debit transactions.

### Part B: Data Analysis

1. Calculate total credit and debit amounts.
2. Calculate the average transaction amount.
3. Find the branch with the highest transaction volume.
4. Identify the most frequently used transaction channel.
5. Calculate customer-wise total debit amounts.
6. Find the top 10 customers by total transaction value.
7. Calculate account-type-wise average balance.
8. Find monthly credit and debit totals.
9. Compare transaction behavior across genders.
10. Calculate the percentage of credit and debit transactions.

### Part C: NumPy Tasks

1. Convert transaction amounts into a NumPy array.
2. Calculate mean, median, variance, and standard deviation.
3. Find transactions above the 90th percentile.
4. Calculate the difference between credit and debit totals.
5. Create a NumPy array representing transaction categories using numerical encoding.

### Part D: Visualization

Create at least five meaningful visualizations:

1. Credit-versus-debit transaction comparison.
2. Transaction channel distribution.
3. Monthly transaction trend.
4. Age-group-wise transaction amount using a box plot.
5. Branch-wise transaction volume.
6. Correlation heatmap.

## Business Questions

1. Which transaction channel is most popular?
2. Which branch handles the highest transaction volume?
3. Which age group has the highest average transaction amount?
4. Are customers spending more than they are depositing?
5. What strategies can improve digital banking adoption?

---

# Case 3: Hospital Patient and Healthcare Analysis

## Business Scenario

A hospital management team wants to understand patient demographics, admission patterns, treatment costs, and department performance.

## Dataset

Use the `hospital_data.csv` dataset with the following columns:

| Column | Description |
|---|---|
| `Patient_ID` | Unique patient ID |
| `Age` | Patient age |
| `Gender` | Patient gender |
| `Department` | Hospital department |
| `Admission_Date` | Admission date |
| `Discharge_Date` | Discharge date |
| `Diagnosis` | Medical diagnosis |
| `Treatment_Cost` | Total treatment cost |
| `Stay_Days` | Number of hospital stay days |
| `Doctor_ID` | Doctor identifier |
| `Payment_Mode` | Payment method |
| `Patient_Status` | Discharged or referred |

## Tasks

### Part A: Data Cleaning

1. Load and inspect the dataset.
2. Identify missing and duplicate values.
3. Convert admission and discharge dates into datetime format.
4. Check for negative treatment costs.
5. Identify invalid patient ages.
6. Calculate hospital stay duration using admission and discharge dates.
7. Categorize patients into age groups.

### Part B: Data Analysis

1. Calculate total patient admissions.
2. Find the department with the highest patient count.
3. Calculate average treatment cost by department.
4. Find the most common diagnosis.
5. Calculate average hospital stay duration.
6. Identify the department with the longest average patient stay.
7. Find the top 10 most expensive treatments.
8. Calculate gender-wise patient distribution.
9. Analyze monthly admission trends.
10. Calculate the relationship between stay duration and treatment cost.

### Part C: NumPy Tasks

1. Calculate the mean, median, and standard deviation of treatment costs.
2. Find patients whose treatment cost exceeds the 75th percentile.
3. Calculate the 90th percentile of hospital stay duration.
4. Calculate department-wise numerical statistics.
5. Use NumPy conditional operations to categorize treatment costs as Low, Medium, or High.

### Part D: Visualization

Create at least five meaningful visualizations:

1. Department-wise patient admissions.
2. Age distribution using a histogram.
3. Treatment cost distribution using a box plot.
4. Monthly admission trends.
5. Diagnosis frequency using a count plot.
6. Correlation heatmap between numerical variables.

## Business Questions

1. Which department receives the highest number of patients?
2. Which department has the highest average treatment cost?
3. Is a longer hospital stay associated with higher treatment costs?
4. Which age group requires the most hospital services?
5. How can the hospital improve resource allocation?

---

# Case 4: Student Academic Performance Analysis

## Business Scenario

An educational institution wants to evaluate student performance, attendance, subject-wise results, and the relationship between attendance and academic scores.

## Dataset

Use the `student_performance.csv` dataset with the following columns:

| Column | Description |
|---|---|
| `Student_ID` | Unique student ID |
| `Name` | Student name |
| `Gender` | Student gender |
| `Department` | Academic department |
| `Attendance` | Attendance percentage |
| `Maths` | Mathematics marks |
| `Science` | Science marks |
| `English` | English marks |
| `Computer` | Computer marks |
| `Assignment_Score` | Assignment marks |
| `Internal_Score` | Internal assessment marks |
| `Final_Exam` | Final examination marks |

## Tasks

### Part A: Data Cleaning

1. Load the dataset and inspect all columns.
2. Find missing and duplicate records.
3. Identify marks outside the valid range.
4. Handle missing numerical values appropriately.
5. Check attendance percentages for invalid values.
6. Create a `Total_Marks` column.
7. Create an `Average_Marks` column.
8. Create a `Result` column using a passing criterion of 40% average marks.

### Part B: Data Analysis

1. Calculate the overall class average.
2. Find the top 10 performing students.
3. Identify the lowest-performing 10 students.
4. Calculate subject-wise average marks.
5. Find the department with the highest average score.
6. Calculate gender-wise academic performance.
7. Find the percentage of students who passed and failed.
8. Identify students with attendance below 75%.
9. Analyze the relationship between attendance and final exam marks.
10. Calculate the percentage of students scoring above 80%.

### Part C: NumPy Tasks

1. Convert subject marks into a NumPy matrix.
2. Calculate subject-wise mean and standard deviation.
3. Find the maximum and minimum marks in each subject.
4. Identify students scoring above the overall class average.
5. Calculate percentile rankings for student marks.
6. Use NumPy conditions to categorize students:
   - **Excellent:** 85 and above
   - **Good:** 70-84
   - **Average:** 50-69
   - **Needs Improvement:** Below 50

### Part D: Visualization

Create at least five meaningful visualizations:

1. Subject-wise average marks using a bar chart.
2. Student attendance distribution using a histogram.
3. Gender-wise performance using a box plot.
4. Attendance versus final exam marks using a scatter plot.
5. Department-wise student performance.
6. Subject correlation heatmap.

## Business Questions

1. Which subject has the lowest average performance?
2. Does attendance have a relationship with academic performance?
3. Which department performs best?
4. What percentage of students require academic improvement?
5. What strategies can improve student performance?

---

# Case 5: Retail Store Inventory and Product Performance Analysis

## Business Scenario

A retail company wants to optimize inventory, identify profitable products, analyze stock availability, and understand product demand.

## Dataset

Use the `retail_inventory.csv` dataset with the following columns:

| Column | Description |
|---|---|
| `Product_ID` | Unique product ID |
| `Product_Name` | Product name |
| `Category` | Product category |
| `Supplier` | Supplier name |
| `Purchase_Price` | Product purchase price |
| `Selling_Price` | Product selling price |
| `Stock_Quantity` | Available stock |
| `Units_Sold` | Units sold |
| `Reorder_Level` | Minimum stock level |
| `Warehouse` | Warehouse location |
| `Order_Date` | Order date |
| `Returned_Units` | Returned products |

## Tasks

### Part A: Data Cleaning

1. Load the dataset using Pandas.
2. Identify missing and duplicate records.
3. Check for negative inventory values.
4. Identify products with selling prices below purchase prices.
5. Convert `Order_Date` into datetime format.
6. Create a `Profit_Per_Unit` column.
7. Create a `Total_Revenue` column.
8. Create a `Total_Profit` column.
9. Calculate the `Return_Rate` for each product.
10. Create a `Stock_Status` column:
   - Out of Stock
   - Low Stock
   - Sufficient Stock

### Part B: Data Analysis

1. Calculate total inventory value.
2. Find the top 10 products by revenue.
3. Identify the top 10 most profitable products.
4. Calculate category-wise revenue and profit.
5. Find suppliers providing the highest number of products.
6. Identify products requiring immediate restocking.
7. Calculate warehouse-wise inventory value.
8. Find products with the highest return rates.
9. Calculate average profit margin by category.
10. Identify products with high sales but low remaining inventory.

### Part C: NumPy Tasks

1. Convert stock quantities into a NumPy array.
2. Calculate mean, median, and standard deviation of inventory.
3. Find products with stock quantities below the average.
4. Calculate profit margins using NumPy operations.
5. Use NumPy conditional operations to identify products requiring restocking.
6. Calculate the 90th percentile of units sold.

### Part D: Visualization

Create at least five meaningful visualizations:

1. Category-wise revenue using a bar chart.
2. Profit comparison by product category.
3. Stock quantity distribution using a histogram.
4. Purchase price versus selling price using a scatter plot.
5. Warehouse-wise inventory distribution.
6. Stock status distribution using a count plot.
7. Product category correlation heatmap for numerical columns.

## Business Questions

1. Which product category generates the highest profit?
2. Which products should be reordered immediately?
3. Which supplier contributes the most inventory?
4. Which products have the highest return rate?
5. How can the company reduce inventory costs while maintaining product availability?

---

# Final Submission Requirements

For each of the five case studies, submit:

- **Python Notebook (`.ipynb`)**
  - Complete source code
  - Data cleaning
  - Data analysis
  - NumPy calculations
  - Matplotlib visualizations
  - Seaborn visualizations
- **Dataset (`.csv`)**
  - Use the provided dataset or create a realistic synthetic dataset for each case.
- **Analysis Report (`.pdf`)**
  - Key findings
  - Important visualizations
  - Business insights
  - Recommendations

## Evaluation Criteria

| Evaluation Component | Marks |
|---|---:|
| Data loading and understanding | 10 |
| Data cleaning and preprocessing | 15 |
| Pandas operations | 20 |
| NumPy operations | 15 |
| Matplotlib visualizations | 15 |
| Seaborn visualizations | 15 |
| Business insights and conclusions | 10 |
| **Total** | **100** |

# Final Challenge

After completing all five cases, answer the following:

1. Which case required the most complex data cleaning?
2. Which case involved the most numerical analysis?
3. Which visualization techniques were most useful for identifying patterns?
4. How does Pandas simplify data analysis compared to working with basic Python lists?
5. How does NumPy improve numerical computation?
6. What are the key differences between Matplotlib and Seaborn?

> **Note:** This assignment is designed to test practical data analysis skills using only Pandas, NumPy, Matplotlib, and Seaborn. No machine learning, predictive modeling, or advanced AI techniques are required.
