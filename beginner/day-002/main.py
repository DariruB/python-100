# Day 2 - Tip Calculator
# Learning: Data types, type conversion, mathematical operations, f-strings
print('Welcome to the tip calculator.')
bill  = float(input('What was the total bill? $'))
tip = int(input('How much tip would you like to give? 10, 12, or 15? '))
people = int(input('How many people to split the bill? '))
final_bill_per_person = round(((tip / 100) * bill + bill) / people, 2)
print(f'Each person should pay: ${final_bill_per_person}')
