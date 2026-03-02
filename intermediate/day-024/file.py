FILE = 'C:\\Users\\A73913507\\VSCodeProjects\\python-100\\intermediate\\day-024\\text.txt'

file = open(FILE)

print(file.read())

# with open("new_file.txt", mode = 'a') as file:
#     file.write('1\n2\n3\n')
    
ls = []
with open('new_file.txt','r') as file1:
    ls = [int(line.strip()) for line in file1 if line.strip()]
    
print(ls)  