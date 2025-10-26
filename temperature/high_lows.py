import csv
from matplotlib import pyplot as plt
from datetime import datetime


# Get dates and high temperatures from file.
filename = r'temperature\death_valley_2021_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    dates, highs, lows = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[2], "%Y-%m-%d")
        try:
            t_max = int(row[3])
            t_min = int(row[4])
        except ValueError:
            print(f"Missing data for {row}")
        else:
            dates.append(current_date)
            highs.append(t_max)
            lows.append(t_min)

#plot data
fig = plt.figure(figsize=(12,6))
fig.autofmt_xdate() 
plt.plot(dates, highs, c='red', alpha=0.5)
plt.plot(dates, lows, c='blue', alpha=0.5)
plt.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)

#format plot

plt.title("Daily high and low temperatures, 2021", fontsize=24)
plt.xlabel('', fontsize=16)
plt.ylabel("Temperature (F)", fontsize=16)
fig.autofmt_xdate()
plt.tick_params(axis='both', which='major', labelsize=16)
plt.show()