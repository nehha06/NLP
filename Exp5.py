word = input("Enter word: ")

if word.endswith("ing"):
    print("Stem:", word[:-3])
elif word.endswith("ed"):
    print("Stem:", word[:-2])
elif word.endswith("s"):
    print("Stem:", word[:-1])
else:
    print("Stem:", word)
