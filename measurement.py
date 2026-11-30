def find_letter_value(letter):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    vowels = "aeiou"

    letter = letter.lower()

    if letter in vowels:
        return 0

    if letter in alphabet:
        return alphabet.index(letter) + 1

    return 0

def measurement(split_text):
    results = []

    for word in split_text:
        word_value = 0

        for letter in word:
            word_value += find_letter_value(letter)

        results.append(word_value)

    return results

import matplotlib.pyplot as plt

def generate_histogram(split_text, results):

    if len(split_text) != len(results):
        raise ValueError("The number of words and measurements must match.")

    if len(results) == 0:
        raise ValueError("The results list is empty.")

    plt.bar(split_text, results, edgecolor='black')

    plt.xlabel("Words")
    plt.ylabel("Measurement Value")
    plt.title("Measurement Value of Each Word")

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()