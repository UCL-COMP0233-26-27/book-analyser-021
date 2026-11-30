import measurement 
from measurement import generate_histogram
from measurement import measurement
import split_text
from split_text import split_text
import matplotlib.pyplot as plt
import numpy as np

if __name__ == "__main__":

    # Get the input text
    input_text = input("Please enter the text: ")

    # Split the text into individual words
    word_list = split_text(input_text)

    # Calculate the measurement value of each word
    results = measurement(word_list)

    # Generate the bar chart
    generate_histogram(word_list, results)