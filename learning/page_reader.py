def count_characters(text):
  words = text.split()
  text_without_spaces = "".join(words)
  return len(text_without_spaces)

def read_page(page):
  normal_text = page.get_text()
  sorted_text = page.get_text(sort=True)

  if count_characters(sorted_text) < count_characters(normal_text):
    return normal_text
  else:
    return sorted_text