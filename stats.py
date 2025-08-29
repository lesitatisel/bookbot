def get_num_words(book):
  words = book.split()
  return len(words)

def get_num_characters(book):
  characters = list(book.lower())
  character_dict = {}
  for character in characters:
    if character not in character_dict:
      character_dict[character] = 0
    character_dict[character] += 1
  return character_dict

def sort_on(list):
  return list["num"]

def get_sorted_list_from_dict(dict):
  character_list = []
  for i in dict:
    char_dict = {
      "char": i,
      "num": dict[i],
    }
    character_list.append(char_dict)
  character_list.sort(reverse=True, key=sort_on)
  return character_list
  

