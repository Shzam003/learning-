def is_palindrome(text):
    text = "".join(char.lower() for char in text if char.isalnum())
    return text == text[::-1]

input_text = input ("enter a string:")
if is_palindrome(input_text):
    print(f'"{input_text}" is a palnidrome')
else:
    print(f'"{input_text}  " is not a  palndrome')
