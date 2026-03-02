import pandas as pd

# Read the squirrel census data
data_raw = pd.read_csv('intermediate\\day-025\\squirrel\\2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv')

# Count occurrences of each primary fur color
fur_color_counts = data_raw['Primary Fur Color'].value_counts()

# Print the result
print(fur_color_counts)
fur_color_counts.to_csv('intermediate\\day-025\\squirrel\\fur_color_counts.csv')