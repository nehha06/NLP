from nltk import bigrams

text = "I love natural language processing".split()
print(list(bigrams(text)))
