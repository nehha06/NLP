sentence = "I love NLP"
words = sentence.split()

for w in words:
    if w == "I":
        print(w, "PRON")
    elif w == "love":
        print(w, "VERB")
    else:
        print(w, "NOUN")
