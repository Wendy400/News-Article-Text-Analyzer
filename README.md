# News Article Text Analyzer

The News Article Text Analyzer is a Python application developed to analyse the content of a news article and extract useful information from the text.

The program performs basic text analysis by counting specific words, identifying the most frequently used word, calculating average word length, and counting paragraphs and sentences.

This project was developed for educational purposes to practise Python functions, loops, conditionals, strings and file handling.

## What It Does

The script analyzes an article and reports:

1. How many times a specific word is used
2. The most common word
3. The average word length
4. The number of paragraphs
5. The number of sentences

## Requirements

- Python 3.6 or newer
- VS Code 

## Files

| File | Purpose |
|------|---------|
| `pythonAssessment.py` | The script containing all the analysis functions |
| `news_article.txt` | The article to analyze (must be in the same folder) |

## How to Run

1. Put `pythonAssessment.py` and `news_article.txt` in the same folder.
2. Open a terminal in that folder.
3. Run:

```bash
python pythonAssessment.py
```

### Example Output

```
Count of 'ACME': 3
Most common word: the
Average word length: 4.87
Paragraphs: 6
Sentences: 22
```

(Your numbers will differ depending on the article.)

## Functions

| Function | Description | Returns |
|----------|-------------|---------|
| `get_words(text)` | Helper that lowercases the text and strips punctuation, returning a list of words | `list` |
| `count_specific_word(text, word)` | Counts how many times `word` appears in `text`, ignoring capitalization | `int` |
| `identify_most_common_word(text)` | Finds the word that appears most often | `str` (or `None` if the text is empty) |
| `calculate_average_word_length(text)` | Calculates the average number of letters per word | `float` |
| `count_paragraphs(text)` | Counts non-empty lines as paragraphs | `int` |
| `count_sentences(text)` | Counts sentences by splitting on `.`, `!`, and `?` | `int` |

## Using the Functions in Your Own Code

The functions can be imported without running the analysis:

```python
from pythonAssessment import count_specific_word

text = "Python is great. Python is powerful."
print(count_specific_word(text, "python"))  # 2
```

## Changing the Search Word

Open `pythonAssessment.py`, find this line near the bottom, and replace `"ACME"` with any word you want to count:

```python
print("Count of 'ACME':", count_specific_word(article_text, "ACME"))
```

## How It Works

- **Regular expressions (`re`)** are used to pull out words and to split text into sentences.
- **For loops** count words and build the word-frequency dictionary.
- **A while loop** adds up word lengths for the average.
- **If/else statements** handle empty text and tally word counts.

## Known Limitations

- **Paragraphs** are counted as non-empty lines. If an article has hard line breaks inside a paragraph, the count will be too high.
- **Sentences** are split on `.`, `!`, and `?`, so abbreviations like "Dr." or decimals like "3.5" may be counted as extra sentence breaks.
- **Words** are made of letters, digits, and apostrophes, so hyphenated words like "fast-growing" are treated as two words.
- **Ties:** if two words are equally common, the one that appears first in the text is returned.