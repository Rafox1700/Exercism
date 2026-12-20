def is_isogram(phrase):
    phrase = "".join([char for char in phrase.lower() if char.isalpha()])
    return len(phrase) == len(set(phrase))
