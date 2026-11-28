from src.Steps.Stemmer import PorterStemmer


stemmer = PorterStemmer()

words = ["generalizations", "relational", "caresses", "hopping", "agreed", "feed", "connected"]
for w in words:
    print(w, "->", stemmer.stem(w))

print(stemmer.transform_sentence("The cats are running quickly"))

# edge cases
try:
    stemmer.stem(123)
except TypeError as e:
    print("Error:", e)

try:
    stemmer.stem("")
except TypeError as e:
    print("Error: you must handle empty string", e)