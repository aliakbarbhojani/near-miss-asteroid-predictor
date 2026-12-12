import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('asteroids_data.csv')
per_day = df.groupby('date').size()

per_day.plot(kind='bar', title='Number of Asteroids per Day')
plt.ylabel('Number of Asteroids')
plt.tight_layout()
plt.savefig('asteroids_per_day.png')
plt.close()

non_hazardous = df[~df['hazardous']]
hazardous = df[df['hazardous']]

plt.scatter(non_hazardous['miss_distance'] / 1_000_000, non_hazardous['size'], label='Not hazardous')
plt.scatter(hazardous['miss_distance'] / 1_000_000, hazardous['size'], color='red', label='Hazardous')
plt.xlabel('Miss distance (million km)')
plt.ylabel('Size (m)')
plt.title('Asteroid size vs miss distance')
plt.legend()
plt.tight_layout()
plt.savefig('size_vs_distance.png')
plt.close()