# re is Python's built-in "regular expressions" module.
# It lets us search and split text using patterns.
import re


def get_words(text):
    """Return a list of lowercase words with punctuation removed."""
    # text.lower() makes everything lowercase so "The" and "the" match.
    # re.findall() returns every piece of text that matches the pattern.
    # The pattern [a-z0-9']+ means "one or more letters, digits, or
    # apostrophes in a row". Anything else (spaces, periods, commas,
    # quotes) acts as a separator and is dropped.
    return re.findall(r"[a-z0-9']+", text.lower())


def count_specific_word(text, word):
    """Count how many times a specific word appears in the text."""
    # Reuse get_words so punctuation doesn't break matches
    # (for example "Python." still counts as "python").
    words = get_words(text)

    # Lowercase the search word so capitalization doesn't matter.
    word = word.lower()

    # Start the counter at zero.
    count = 0

    # FOR LOOP: go through every word in the article one at a time.
    for each_word in words:
        # IF STATEMENT: only add to the count when the word matches.
        if each_word == word:
            count = count + 1

    # Send the final count back to whoever called the function.
    return count


def identify_most_common_word(text):
    """Return the word that appears most often in the text."""
    words = get_words(text)

    # If the text has no words, there is no "most common" word,
    # so return None (Python's way of saying "nothing").
    if len(words) == 0:
        return None

    # A dictionary stores pairs of key: value.
    # Here each key is a word and each value is how many times it appeared.
    word_counts = {}

    # FOR LOOP: look at every word in the article.
    for word in words:
        # IF/ELSE: if we've seen this word before, add 1 to its count.
        if word in word_counts:
            word_counts[word] = word_counts[word] + 1
        # Otherwise this is the first time, so start its count at 1.
        else:
            word_counts[word] = 1

    # Now find the word with the highest count.
    # We track the best word and its count as we go.
    most_common = None
    highest = 0

    # .items() gives us each word and its count together.
    for word, count in word_counts.items():
        # If this word beats the current highest, it becomes the new leader.
        if count > highest:
            highest = count
            most_common = word

    # Return the winning word.
    return most_common


def calculate_average_word_length(text):
    """Return the average word length as a float."""
    words = get_words(text)

    # Avoid dividing by zero if there are no words.
    if len(words) == 0:
        return 0.0

    # total_letters adds up the length of every word.
    total_letters = 0

    # i is the position (index) in the list, starting at the first word.
    i = 0

    # WHILE LOOP: keep going as long as i is still a valid position.
    while i < len(words):
        # len(words[i]) is the number of letters in the current word.
        total_letters = total_letters + len(words[i])
        # Move to the next word. Forgetting this line would loop forever.
        i = i + 1

    # Average = total letters divided by number of words.
    # The / operator always gives a float (decimal number) in Python.
    return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (non-empty lines) as an int."""
    count = 0

    # text.split("\n") breaks the text into a list of lines.
    # "\n" is the newline character (what Enter inserts).
    for line in text.split("\n"):
        # .strip() removes spaces and blank space from both ends.
        # If something is left, the line has real text, so it's a paragraph.
        # Blank lines between paragraphs are skipped.
        if line.strip() != "":
            count = count + 1

    return count


def count_sentences(text):
    """Return the number of sentences as an int."""
    # re.split() cuts the text wherever the pattern matches.
    # [.!?]+ means "one or more periods, exclamation marks, or question
    # marks", the characters that end a sentence. The + handles "..." or "?!"
    # as a single break.
    sentences = re.split(r"[.!?]+", text)

    count = 0

    # Splitting leaves an empty piece after the last punctuation mark,
    # so we only count pieces that contain real text.
    for sentence in sentences:
        if sentence.strip() != "":
            count = count + 1

    return count


# This block only runs when you run this file directly
# (for example: python pythonAssessment.py).
# If another file imports these functions (like the autograder does),
# this block is skipped, so the functions can be tested on their own.
if __name__ == "__main__":
    # "with open(...)" opens the file and closes it automatically afterward.
    # "r" means read mode, and utf-8 handles special characters correctly.
    with open("news_article.txt", "r", encoding="utf-8") as file:
        # .read() loads the entire file into one string.
        article_text = file.read()

    # Run each analysis and print a label with the result.
    print("Count of 'ACME':", count_specific_word(article_text, "ACME"))
    print("Most common word:", identify_most_common_word(article_text))

    # round(..., 2) trims the average to two decimal places for readability.
    print("Average word length:", round(calculate_average_word_length(article_text), 2))
    print("Paragraphs:", count_paragraphs(article_text))
    print("Sentences:", count_sentences(article_text))