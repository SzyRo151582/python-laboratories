text = "alice has a cat"
letters = 0
spacing = 0
dictionary = {}

for letter in text:
    if letter == ' ':
        spacing += 1
    else:
        letters += 1
        if letter in dictionary:
            dictionary[letter] += 1
        else:
            dictionary[letter] = 1

print(f"Number of letters in text: {letters}")
print(f"Text character count: {dictionary}")
