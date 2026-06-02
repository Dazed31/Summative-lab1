import re

# Read the news article
with open("news_article.txt", "r") as file:
    article = file.read()


def count_specific_word(text, search_word):
    words = re.findall(r'\b\w+\b', text.lower())

    count = 0

    for word in words:
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    if text == "":
        return None

    words = re.findall(r'\b\w+\b', text.lower())

    word_counts = {}

    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common_word = ""
    highest_count = 0

    for word in word_counts:
        if word_counts[word] > highest_count:
            highest_count = word_counts[word]
            most_common_word = word

    return most_common_word


def calculate_average_word_length(text):
    words = re.findall(r'\b\w+\b', text)

    if len(words) == 0:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


def count_paragraphs(text):
    if text == "":
        return 1

    paragraphs = text.split("\n\n")

    count = 0

    for paragraph in paragraphs:
        if paragraph.strip() != "":
            count += 1

    return count


def count_sentences(text):
    if text == "":
        return 1

    count = 0
    i = 0

    while i < len(text):
        if text[i] in ".!?":
            count += 1
        i += 1

    return count


# Display results
print("Count of 'the':", count_specific_word(article, "the"))
print("Most common word:", identify_most_common_word(article))
print("Average word length:", calculate_average_word_length(article))
print("Number of paragraphs:", count_paragraphs(article))
print("Number of sentences:", count_sentences(article))