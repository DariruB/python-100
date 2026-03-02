def calculate_love_score(name_fem, name_male):
    true_times, love_times = 0, 0
    combo_name = (name_fem + name_male).upper()
    for letter in combo_name:
        if letter in "TRUE":
            true_times += 1
    print(f'Total = {true_times}')
    
    for letter in combo_name:
        if letter in "LOVE":
            love_times += 1
    print(f'Total = {love_times}')
    print(f'{true_times}{love_times}')
    
calculate_love_score("Kanye West", "Kim Kardashian")
