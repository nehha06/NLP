# English to French translation using simple dictionary

eng_word = input("Enter English word: ").lower()

dictionary = {
    "hello": "bonjour",
    "thank you": "merci",
    "good morning": "bonjour",
    "bye": "au revoir"
}

if eng_word in dictionary:
    print("French Translation:", dictionary[eng_word])
else:
    print("Translation not available")
