import re

text = "I love NLP"
pattern = "NLP"

if re.search(pattern, text):
    print("Pattern found")
