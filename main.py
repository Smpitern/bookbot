import sys

def get_book_text(file_path):
    with open(file_path, encoding="utf-8") as f:
        file_content = f.read()
        return file_content

from stats import get_num_words

from stats import get_num_letters

from stats import print_report

#def main():
#    num_words=get_num_words(get_book_text("books/frankenstein.txt"))
#    print(f"{num_words} words found in the document")

def main():
    if len(sys.argv)==2:
        path_of_file = sys.argv[1]
        book = get_book_text(path_of_file)
        num_words = get_num_words(book)
        #print(f"{num_words} words found in the document")

        book_lett = get_num_letters(book)
        #print(book_lett)
        print_report(book_lett, path_of_file, num_words)
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

main()




