 
def get_list_of_names():
    with open('intermediate\\day-024\\email\\Input\\Names\\invited_names.txt', mode = 'r') as name_file:
        return name_file.read().splitlines()
        
def get_shema(name):
    with open('intermediate\\day-024\\email\\Input\\Letters\\starting_letter.txt', mode = 'r') as content:
        return content.read().replace('[name]', name)
    
def write_letter(name):
    with open(f'intermediate\\day-024\\email\\Output\\ReadyToSend\\letter_to_{name}.txt', mode = 'w') as letter:
        letter.write(get_shema(name))   
        
for name in get_list_of_names():
    write_letter(name) 