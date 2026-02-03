
def funny_phrase(sentence):
    words = sentence.split()
    # apply double_vowel to every other word starting from index 1
    for i in range(1, len(words), 2):
        words[i] = double_vowel(words[i])
    return " ".join(words)
