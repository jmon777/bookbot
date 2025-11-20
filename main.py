import sys
from stats import word_count, char_count, sort_char_counts


def get_book_text(book_path):
    with open(book_path) as f:
        contents = f.read()
        return contents


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    text = get_book_text(book_path)
    count = word_count(text)
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    counts = char_count(text)
    sorted_chars = sort_char_counts(counts)
    for item in sorted_chars:
        ch = item["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {item['num']}")
    print("============= END ===============")    
main()
