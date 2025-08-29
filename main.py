import sys
from stats import get_num_words, get_num_characters, get_sorted_list_from_dict

def get_books_text(path_to_file):
  with open(path_to_file) as file:
    file_contents = file.read()
    return file_contents

def print_report(book_path, num_words, sorted_dict):
  print("=========== BOOKBOT ===========")
  print(f"Analyzing book found at {book_path}")
  print("--------- Word Count ----------")
  print(f"Found {num_words} total words")
  print("-------- Character Count ------")
  for item in sorted_dict:
    if item["char"].isalpha():
      print(f"{item["char"]}: {item["num"]} ")
  print("------------ END --------------")

def main():
  if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  book_path = sys.argv[1]
  
  book = get_books_text(book_path)
  num_words = get_num_words(book)
  char_count = get_num_characters(book)
  sorted_dict = get_sorted_list_from_dict(char_count)
  print_report(book_path, num_words, sorted_dict)


main()