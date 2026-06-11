import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("data/healthy_diet_calorie_intake.csv")

# Explore the dataset
print(df["Gender"].value_counts())
print(df["Diet_Type"].value_counts())
print(df["Health_Status"].value_counts())
print(df["Activity_Level"].value_counts())

# Check for duplicate records
print("Duplicate rows:", df.duplicated().sum())

# Analyze average BMI by gender
print(df.groupby("Gender")["BMI"].mean())

# Analyze average calories consumed by activity level
print(df.groupby("Activity_Level")["Daily_Calorie_Consumed"].mean())

# Analyze average water intake by health status
print(df.groupby("Health_Status")["Water_Intake_Liters"].mean())

# Display the top 10 highest BMI records
top_bmi = df.nlargest(10, "BMI")
print(top_bmi[["Person_ID", "BMI", "Health_Status"]])

# Display the top 10 lowest BMI records
low_bmi = df.nsmallest(10, "BMI")
print(low_bmi[["Person_ID", "BMI", "Health_Status"]])

# Visualization 1: Distribution of BMI
plt.figure(figsize=(8, 5))
plt.hist(df["BMI"], bins=20)
plt.title("Distribution of BMI")
plt.xlabel("BMI")
plt.ylabel("Number of People")
plt.grid(alpha=0.3)
plt.show()

# Visualization 2: Average BMI by activity level
avg_bmi = df.groupby("Activity_Level")["BMI"].mean().sort_values()

plt.figure(figsize=(8, 5))
plt.bar(avg_bmi.index, avg_bmi.values)
plt.title("Average BMI by Activity Level")
plt.xlabel("Activity Level")
plt.ylabel("Average BMI")
plt.xticks(rotation=20)
plt.grid(axis="y", alpha=0.3)
plt.show()

# Visualization 3: Relationship between age and BMI
plt.figure(figsize=(8, 5))
plt.scatter(df["Age"], df["BMI"], alpha=0.5)
plt.title("Age vs BMI")
plt.xlabel("Age")
plt.ylabel("BMI")
plt.grid(alpha=0.3)
plt.show()

# Visualization 4: Average water intake by health status
water = df.groupby("Health_Status")["Water_Intake_Liters"].mean()

plt.figure(figsize=(8, 5))
plt.bar(water.index, water.values)
plt.title("Average Water Intake by Health Status")
plt.xlabel("Health Status")
plt.ylabel("Water Intake (Liters)")
plt.grid(axis="y", alpha=0.3)
plt.show()

# Visualization 5: Daily calorie requirement vs daily calorie consumed
plt.figure(figsize=(8, 5))
plt.scatter(
    df["Daily_Calorie_Requirement"],
    df["Daily_Calorie_Consumed"],
    alpha=0.5
)
plt.title("Calories Required vs Calories Consumed")
plt.xlabel("Daily Calorie Requirement")
plt.ylabel("Daily Calorie Consumed")
plt.grid(alpha=0.3)
plt.show()
