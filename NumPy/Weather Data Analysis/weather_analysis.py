import pandas as pd
import numpy as np

# Read the CSV file
df = pd.read_csv("weather_data.csv")

# Convert Temperature column to a NumPy array
temperature = df.iloc[:, 1].to_numpy()

print(temperature)

# Basic Level
# Load the weather data from the CSV file into a NumPy array.
# Print the complete dataset.
print(temperature)
# Find the total temperature of all days.
Total_temp=np.sum(temperature)
print(Total_temp)
# Find the average temperature.
Avg_temp=np.mean(temperature)
print(Avg_temp)
# Find the highest temperature.
max_temp=np.max(temperature)
print(max_temp)
# Find the lowest temperature.
low_temp=np.min(temperature)
print(low_temp) 


# Intermediate Level

# Find the hottest day.
Hottest_day=np.argmax(temperature)
print(f"The hottest days by day {Hottest_day+1} with a temperature of {temperature[Hottest_day]}°C.")

# Find the coldest day.
Coldest_day=np.argmin(temperature)
print(f"The coldest day is day {Coldest_day+1} with a temperature of {temperature[Coldest_day]}°C.")

# Count the number of days where the temperature is greater than 35°C.
count_greater_than_35=np.sum(temperature > 35)
print(f"The number of days with temperature greater than 35°C is: {count_greater_than_35}")
# Display all temperatures greater than the average temperature.
hot_temperatures = temperature[temperature > Avg_temp]
print(f"Temperatures greater than the average: {hot_temperatures}")
# Increase all temperatures by 2°C.
temperature_increased =temperature + 2
print(f"The temperatures after increasing by 2°C are: {temperature_increased}")
# Decrease all temperatures by 3°C.
temperature_decreased = temperature - 3
print(f"The temperatures after decreasing by 3°C are: {temperature_decreased}")
# Sort the temperatures in ascending order.
sorted_temp=np.sort(temperature)
print(f"The temperatures sorted in ascending order are: {sorted_temp}")
# Sort the temperatures in descending order.
sorted_temp_desc=np.sort(temperature)[::-1]
print(f"The temperatures sorted in descending order are: {sorted_temp_desc}")
# Find the difference between the highest and lowest temperatures.
temp_diff=np.max(temperature) - np.min(temperature)
print(f"The difference between the highest and lowest temperatures is: {temp_diff}°C.")
# Advanced Level
# Find the standard deviation of the temperatures.
std_dev_temp=np.std(temperature)
print(f"The standard deviation of the temperatures is: {std_dev_temp}°C.")
# Find the variance of the temperatures.
variance_temp=np.var(temperature)
print(f"The variance of the temperatures is: {variance_temp}°C.")
# Find the percentage increase from the first day's temperature to the last day's temperature.
percentage_increase = ((temperature[-1] - temperature[0]) / temperature[0]) * 100
print(f"The percentage increase from the first day's temperature to the last day's temperature is: {percentage_increase}%")
# Display all temperatures below 32°C.
temp_below_32=temperature[temperature < 32]
print(f"The temperatures below 32°C are: {temp_below_32}")
# Find the median temperature.
median_temp=np.median(temperature)
print(f"The median temperature is: {median_temp}°C.")
# Count the number of temperatures between 30°C and 35°C (inclusive).
count_between_30_and_35 =np.sum((temperature >= 30) & (temperature <= 35))
print(f"The number of days with temperatures between 30°C and 35°C is: {count_between_30_and_35}")
# Find the first day where the temperature exceeded 35°C.
first_day =np.argmax(temperature > 35)
if first_day > 0:
    print(f"The first day where the temperature exceeded 35°C is day {first_day + 1} with a temperature of {temperature[first_day]}°C.")
# Find the last day where the temperature exceeded 35°C.
last_day = len(temperature) - 1 - np.argmax(temperature[::-1] > 35)
if last_day > 0:  
    print(f"The last day where the temperature exceeded 35°C is day {last_day + 1} with a temperature of {temperature[last_day]}°C.")
# Display the day number and temperature for all days whose temperature is above the average.
above_avg_days = np.where(temperature > Avg_temp)[0]
for day in above_avg_days:
    print(f"Day {day + 1}: {temperature[day]}°C") 
# Replace all temperatures below 32°C with 32°C.
temperature[temperature < 32] = 32
print(f"The temperatures after replacing values below 32°C with 32°C are: {temperature}")
# Find the percentage of days with temperatures above 35°C.
temp_above_35 = np.sum(temperature > 35)
percentage_above_35 = (temp_above_35 / len(temperature)) * 100    
print(f"The percentage of days with temperatures above 35°C is: {percentage_above_35}%")
# Display only the even temperatures.
even_temperatures = temperature[temperature % 2 == 0]
print(f"The even temperatures are: {even_temperatures}")
# Display only the odd temperatures.
odd_temperatures = temperature[temperature % 2 != 0]
print(f"The odd temperatures are: {odd_temperatures}")
# Reverse the order of the temperature array.
reversed_temp = temperature[::-1]
print(f"The temperatures in reverse order are: {reversed_temp}")
# Find the range of temperatures using the formula:
temp_range = np.max(temperature) - np.min(temperature)
print(f"The range of temperatures is: {temp_range}°C.")
