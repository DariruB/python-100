import pandas

data = pandas.read_csv('intermediate\\day-025\\weather_data.csv')

data_dict = data.to_dict()
print(data_dict)
l = data['temp'].to_list()
print(data['temp'].max())

print(data[data.day == 'Monday'])


print(data[data.temp == data.temp.max()])

print(data[data.day == 'Monday'].temp)

# Create a DataFrame
data_raw = {'name': ['Alice', 'Bob'], 'age': [25, 30]}
df = pandas.DataFrame(data_raw)
df.to_csv('intermediate\\day-025\\new_data.csv')