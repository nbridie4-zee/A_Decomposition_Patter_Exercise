def double_vowel(text):
    vowels = "aeiou"
    result = ""

    for char in text:
        if char in vowels:
            result += char * 2
        else:
            result += char

    return result
