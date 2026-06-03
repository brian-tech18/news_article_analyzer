# assignment: news article text analyzer
# description: simple functions to count words, sentences, and paragraphs

import time
def count_specific_word(text, word):
    # check for empty text directly
    if len(text) == 0:
        return 0

    all_words = text.lower().split()
    match_count = 0

    for single_word in all_words:
        if single_word == word.lower():
            match_count = match_count + 1

    return match_count


def identify_most_common_word(text):
    # check for empty text directly
    if len(text) == 0:
        return None

    all_words = text.lower().split()
    most_frequent_word = ""
    highest_count = 0

    # basic loop inside a loop to count each item simply
    for word1 in all_words:
        current_count = 0
        for word2 in all_words:
            if word1 == word2:
                current_count = current_count + 1

        if current_count > highest_count:
            highest_count = current_count
            most_frequent_word = word1

    return most_frequent_word


def calculate_average_word_length(text):
    # check for empty text directly
    if len(text) == 0:
        return 0.0

    all_words = text.split()
    total_letters = 0
    total_words = len(all_words)

    if total_words == 0:
        return 0.0

    for single_word in all_words:
        # just take the raw length of each item
        total_letters = total_letters + len(single_word)

    # convert division answer to a float representation
    return float(total_letters / total_words)


def count_paragraphs(text):
    # check for empty text directly
    if len(text) == 0:
        return 1

    # cut blocks based on double enter breaks
    chunks = text.split("\n\n")
    return len(chunks)


def count_sentences(text):
    # check for empty text directly
    if len(text) == 0:
        return 1

    sentence_count = 0
    for character in text:
        # manually check characters one by one
        if character == ".":
            sentence_count = sentence_count + 1
        elif character == "!":
            sentence_count = sentence_count + 1
        elif character == "?":
            sentence_count = sentence_count + 1

    if sentence_count == 0:
        return 1

    return sentence_count


# main choice menu system
def main():
    sample_article = "Developing a Python program that can perform various text analysis tasks on a given news article. This lab is fun!"

    while True:
        print("News Analysis Interface")
        print("1. Search specific word frequency")
        print("2. Display most common word")
        print("3. Show average word length")
        print("4. Count total paragraphs")
        print("5. Count total sentences")
        print("6. Exit program")

        choice = input("Select an option (1-6): ")

        if choice == "1":
            search_target = input("Enter target search term: ")
            frequency = count_specific_word(sample_article, search_target)
            print("Occurrences found:", frequency)

        elif choice == "2":
            common = identify_most_common_word(sample_article)
            print("Most frequent item:", common)

        elif choice == "3":
            avg_len = calculate_average_word_length(sample_article)
            print("Average letters per word:", avg_len)

        elif choice == "4":
            paragraphs = count_paragraphs(sample_article)
            print("Total paragraph blocks:", paragraphs)

        elif choice == "5":
            sentences = count_sentences(sample_article)
            print("Total structural sentences:", sentences)

        elif choice == "6":
            print("Exiting program...")
            time.sleep(2)
            break

        else:
            print("Invalid selection. Try again.")

if __name__ == "__main__":
    main()
