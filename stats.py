def count_words(contents):
    """Counts the words in a piece of text."""
    return len(contents.split())

def count_characters(contents):
    """Counts all characters in a piece of text."""
    chars = {}
    for c in contents:
        c = c.lower()
        chars[c] = chars.get(c, 0) + 1

    return chars

def sort_on(items):
    """Returns the value of the num key from a dictionary."""
    return items["num"]

def organize_character_counts(char_counts):
    """Organizes a character count dict into a list of dicts."""
    organized_chars = []
    for char, count in char_counts.items():
        char_count = {
            "char": char,
            "num": count,
        }
        organized_chars.append(char_count)
        
    organized_chars.sort(reverse=True, key=sort_on)
    return organized_chars