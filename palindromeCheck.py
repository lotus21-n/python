word = "madam"
reverse = ""

for i in range(len(word) - 1, -1, -1):      # start, stop, stepcl
    reverse += word[i]
print(reverse)

if word == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")