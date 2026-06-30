import pandas as pd
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/ValdisW/datasets/master/video-game-sales.csv"
df = pd.read_csv(url)

print(df.shape)
print(df.info())
print(df.head())
print(df.isnull().sum())

# drop rows missing Year or Publisher — under 2% of data, no fake values
df = df.dropna(subset=['Year', 'Publisher'])

# confirm it worked
print(df.shape)
print(df.isnull().sum())

print(df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False))

# Q2 — top publishers
print(df.groupby('Publisher')['Global_Sales'].sum().sort_values(ascending=False))

# Q3 — top platforms
print(df.groupby('Platform')['Global_Sales'].sum().sort_values(ascending=False))

genre_sales = df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)

genre_sales.plot(kind = 'bar')
plt.title('Total Global Sales by Genre')
plt.ylabel('Global Sales (millions)')
plt.savefig('sales_by_genre.png' , bbox_inches = 'tight')
plt.close()

pub_sales = df.groupby('Publisher')['Global_Sales'].sum().sort_values(ascending=False).head(10)

pub_sales.plot(kind = 'bar')
plt.title('Total 10 Publishers acc to Global Sales ')
plt.ylabel('Global sales(millions)')
plt.savefig('sales_by_publishers.png', bbox_inches = 'tight')
plt.close()

plat_sales = df.groupby('Platform')['Global_Sales'].sum().sort_values(ascending=False).head(10)
plat_sales.plot(kind = 'bar')
plt.title('Top 10 platforms by Global Sales')
plt.ylabel('Global Sales(In millions)')
plt.savefig('sales_by_platform.png', bbox_inches = 'tight')
plt.close()