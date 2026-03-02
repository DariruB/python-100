def caesar(start_text, shift_amount, cipher_direction):
    result = ''
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    if cipher_direction == 'decode':
        for char in start_text:
            if char in alphabet:
                letter_index = alphabet.index(char)
                new_index = (letter_index + shift_amount) % 26
                result += alphabet[new_index]
            else:
                result += char
    elif cipher_direction == 'encode':
        for char in start_text:
            if char in alphabet:
                letter_index = alphabet.index(char)
                new_index = (letter_index - shift_amount) % 26
                result += alphabet[new_index]
            else:
                result += char 
    else:
        print("Invalid operation. Please choose 'encode' or 'decode'.")                  
    return result


operation = input('Type "encode" to encrypt, type "decode" to decrypt: ')
print(f"You chose to {operation} the message.")
text = input('Type your message: ').lower()
shift = int(input('Type the shift number: '))
print(f"The {operation}d text is: {caesar(start_text=text, shift_amount=shift, cipher_direction=operation)}")
