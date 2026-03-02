import csv

# weather = []

# with open('intermediate\\day-025\\weather_data.csv', 'r') as file:
#     weather.append(file.readlines())
    
# print(weather)

with open('intermediate\\day-025\\weather_data.csv', 'r') as file:
    data = csv.reader(file)
    temperatures = []
    for row in data:
        if row[1].isdigit():
            temperatures.append(int(row[1]))
        print(row)
    print(temperatures)    
