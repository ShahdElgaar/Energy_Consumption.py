import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('default')
sns.set_theme()

df = pd.read_csv("energy_data.csv")

df['SquareFootage'] = (
    df['SquareFootage']
    .astype(str)
    .str.replace('m2', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

df['Energy_Consumption'] = (
    df['Energy_Consumption']
    .astype(str)
    .str.replace('kWh', '', regex=False)
    .str.replace(',', '', regex=False)
    .astype(float)
)

neighborhood_counts = df['Neighborhood'].value_counts()

plt.figure(figsize=(12,5))
plt.title('Most Popular Neighborhoods', fontsize=14)
plt.bar(neighborhood_counts.index, neighborhood_counts.values,color='purple')
plt.xticks(rotation=60)
plt.xlabel('Neighborhood')
plt.ylabel('Number of Buildings')
plt.tight_layout()
plt.show()

print("\nTop 3 Neighborhoods:")
print(neighborhood_counts.head(3))


plt.figure(figsize=(10,6))
sns.boxplot(x='Building_Type', y='Energy_Consumption', data=df,color='purple')
plt.title("Energy Consumption Distribution by Building Type")
plt.xlabel("Building Type")
plt.ylabel("Energy Consumption (kWh)")
plt.show()

avg_consumption = df.groupby("Building_Type")['Energy_Consumption'].mean()
print("\nAverage Energy Consumption per Building Type:")
print(avg_consumption)
print("\nHighest Average Consumption:", avg_consumption.idxmax())


plt.figure(figsize=(10,6))
sns.regplot(
    data=df,
    x='SquareFootage',
    y='Energy_Consumption',color='purple',line_kws={'color': 'black'})
plt.title("Building Size vs Energy Consumption")
plt.xlabel("Square Footage")
plt.ylabel("Energy Consumption (kWh)")
plt.show()

plt.figure(figsize=(8,5))
sns.regplot(data=df, x='SquareFootage', 
            y='Energy_Consumption',color='purple',line_kws={'color': 'black'})
plt.title("Relationship Between Building Size and Energy Consumption")
plt.xlabel("Square Footage")
plt.ylabel("Energy Consumption (kWh)")
plt.show()

avg_energy_by_gov = df.groupby('Governorate')['Energy_Consumption'].mean().sort_values(ascending=False)

plt.figure(figsize=(10,5))
avg_energy_by_gov.plot(kind='bar', color='purple',line_kws={'color': 'black'})
plt.title("Average Energy Consumption by Governorate")
plt.xlabel("Governorate")
plt.ylabel("Average Energy Consumption (kWh)")
plt.xticks(rotation=45)
plt.show()


avg_energy_by_gov.head(3)