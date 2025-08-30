
# Generate synthetic daily temperature data for 365 days.
import numpy as np
temp=np.random.randint(5,40,size=365)

# Calculate:
# Average temperature for the year.
avg_temp=np.mean(temp)
print("Avg temp of the year is: ",avg_temp)

# Hottest and coldest day.
hottest=np.max(temp)
coldest=np.min(temp)
hottest_day=np.argmax(temp)+1
coldest_day=np.argmin(temp)+1
print(f"Coldest temp is {coldest} on {coldest_day}th day")
print(f"hotest temp is {hottest} on {hottest_day}th day")

# Number of days above 30°C.
hot_days = np.count_nonzero(temp > 30)
print("Number of days above 30°C are ",hot_days)

# Monthly average temperatures.
temps_split = np.array_split(temp, 12)
monthly_avg = [np.mean(month) for month in temps_split]
print("monthly avg temp is ",monthly_avg)

# Normalize data (scale between 0 and 1).
normalized = (temp - np.min(temp)) / (np.max(temp) - np.min(temp))
print("normalized data",normalized)