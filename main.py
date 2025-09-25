from stats import count_words, count_characters


def get_book_text(filepath):
    """Gets the book content from a file."""
    with open(filepath, "r", encoding="utf-8") as f:
        contents = f.read()

    return contents
    
def main():
    """Gets book contents and prints to screen."""
    book_contents = get_book_text("books/frankenstein.txt")
    word_count = count_words(book_contents)
    char_count = count_characters(book_contents)
    print(f"Found {word_count} total words")
    print(char_count)
    

main()