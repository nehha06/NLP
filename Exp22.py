sentence = input("Enter dialog: ")

if "hello" in sentence.lower():
    print("Dialog Act: Greeting")
elif "?" in sentence:
    print("Dialog Act: Question")
else:
    print("Dialog Act: Statement")
