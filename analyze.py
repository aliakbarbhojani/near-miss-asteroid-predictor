import pandas as pd

df = pd.read_csv('asteroids_data.csv')

def analyze_top_five_asteroids(data, parameter, ascending=True):
    top_five = data.sort_values(parameter, ascending=ascending).head(5)

    return top_five[['date', 'name', parameter, 'hazardous']]

per_day = df.groupby('date').size()
print(f"\nNumber of asteroids per day: \n{per_day}")

hazardous_asteroids = df[df['hazardous']]
print(f"\nTotal Hazardous asteroids: {len(hazardous_asteroids)}")

reports = [
    ("Top 5 closest asteroids", df, 'miss_distance', True),
    ("Top 5 closest hazardous asteroids", hazardous_asteroids, 'miss_distance', True),
    ("Top 5 biggest asteroids this month", df, 'size', False),
    ("Top 5 biggest hazardous asteroids this month", hazardous_asteroids, 'size', False),
    ("Top 5 fastest asteroids this month", df, 'velocity', False),
    ("Top 5 fastest hazardous asteroids this month", hazardous_asteroids, 'velocity', False),
]

for report_title, data, parameter, ascending in reports:
    print(f"\n{report_title}: \n{analyze_top_five_asteroids(data, parameter, ascending)}")

print(f"\nAverage size, speed and distance (hazardous vs not): \n{df.groupby("hazardous")[["size", "velocity", "miss_distance"]].mean()}")

