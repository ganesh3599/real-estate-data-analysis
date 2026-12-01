import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv(r'C:\Ganesh_Projects\Python_projects\real-estate-data-analysis\data.csv')


## Data Cleaning

df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(df.columns.tolist())    # Remove any leading/trailing whitespace from column names
df=df.drop_duplicates()

#nemerical columns cleaning 
df['price'] = df['price'].astype(str).str.replace(',', '').astype(float)  # Convert price to float after removing commas
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(',', '').astype(int)  # Convert area to int after removing commas
df['area'] = df['area'].astype(str).str.replace(',', '').astype(int)  # Convert area to int after removing commas
#print(df['rate_per_sqft'].head())

# Categorical columns cleaning
df['status'] = df['status'].str.strip().str.lower()  # Clean status column 
df['rera_approval'] = df['rera_approval'].str.strip().str.lower().map({'approved by rera': True, 'not approved by rera': False})  # Clean rera_approval column 
df['flat_type'] = df['flat_type'].str.strip().str.lower()  # Clean flat_type column
#print(df['flat_type'].head(10))

df = df.drop_duplicates()

#print(df)
#print(df.info())

#Question 1 : Which is the costliest flat in the dataset?
costliest_flat = df.loc[df['price'].idxmax()]


print (f"The costliest flat in the dataset is a {costliest_flat['bhk_count']} BHK apartment located in {costliest_flat['locality']}, built by {costliest_flat['builder_name']}, with a total area of {costliest_flat['area']} sqft, priced at {costliest_flat['price']/10000000} Crores. It is currently {costliest_flat['status']} and has a rate per sqft of {costliest_flat['rate_per_sqft']}. The flat type is {costliest_flat['flat_type']} and it is {'approved by RERA' if costliest_flat['rera_approval'] else 'not approved by RERA'}.")

#Question 2 : which locality has the highest average price ?
highest_avg_price_locality = df.groupby('locality')['price'].mean().idxmax() # 
print(f"The locality with the highest average price is {highest_avg_price_locality}.")

#Question 3 : which locality has the highest rate per sqft ?
highest_avg_rate_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest average rate per sqft is {highest_avg_rate_locality}.")  

# Question 4 : Do ready-to-move properties cost more than under-construction properties?
ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties cost more than under-construction properties.")
else:
    print("Under-construction properties cost more than ready-to-move properties.")

# Question 5 :Do RERA-approved properties command a price premium?

rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean() 

if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA-approved properties command a price premium.")  
else:
    print("RERA-approved properties do not command a price premium.")


# Question 6 :How does area (sqft) impact property price?

sns.scatterplot(data=df, x='area', y='price')
plt.show() 
print('the area does not effect the price according to the scatter plot')

# Question 7 :Which BHK configuration is the most expensive on average?

most_expensive_bhk = df.groupby('bhk_count')['price'].mean().idxmax()
print(f"The most expensive BHK configuration on average is {most_expensive_bhk} BHK.")

# Question 8 :Which property type (Apartment, Floor, Plot) is the costliest?

most_expensive_property_type = df.groupby('flat_type')['price'].mean().idxmax()
print(f"The costliest property type on average is {most_expensive_property_type}.")

# Question 9 :Do certain builders or companies consistently price higher?


print("the top 5 builders are ")
top_5_builders = df.groupby('builder_name')['rate_per_sqft'].mean().sort_values(ascending=False).head(5)
for builder, rate in top_5_builders.items():
    print(f"{builder}: {rate}")
# Question 10 :Are larger homes always more expensive per square foot?

sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.show()

print("larger homes are not always more expensive per square foot according to the scatter plot")