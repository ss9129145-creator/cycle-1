msg = input("Enter message: ")
msg = msg.lower()
words = msg.split()
print("Total words:", len(words))
word = input("Enter word to search: ")
if word.lower() in words:
    print("Word is present")
else:
    print("Word is not present")

    
