text = "Hello World"
vowels = "aeiou"
count = 0     # vowel count 
space = 1     # number of words count

for char in text.lower():
    if char in vowels:
        count += 1
    if char == " ":
        space += 1
print(count)
print(space)