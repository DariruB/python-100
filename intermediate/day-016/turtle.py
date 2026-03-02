from prettytable import PrettyTable

table = PrettyTable()
table.add_column('Pokemon', ['Bulbasaur', 'Charmander', 'Squirtle'])
table.add_column('Type', ['Grass', 'Fire', 'Water'])
table.align = 'l'
print(table)