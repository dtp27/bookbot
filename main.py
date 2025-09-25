import sys

from stats import count_words, count_characters, organize_character_counts


def get_book_text(filepath):
    """Gets the book content from a file."""
    with open(filepath, "r", encoding="utf-8") as f:
        contents = f.read()

    return contents

def show_report(word_count, chars):
    """Prints out a report of the character analysis."""
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char_count in chars:
        if char_count["char"].isalpha():
            print(f"{char_count["char"]}: {char_count["num"]}")
    
def main():
    """Gets book contents and prints to screen."""
    book_contents = get_book_text(sys.argv[1])
    word_count = count_words(book_contents)
    char_count = count_characters(book_contents)
    chars_organized = organize_character_counts(char_count)
    show_report(word_count, chars_organized)

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

main()