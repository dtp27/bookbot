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