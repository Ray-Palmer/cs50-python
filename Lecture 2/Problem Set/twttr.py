text = input("Input: ")

output = ''
for letter in text:
    if letter.lower() not in ['a', 'e', 'i', 'o', 'u']:
        output += letter

print("Output: " + output)
