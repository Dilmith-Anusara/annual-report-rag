from token_counter import count_tokens

max_tokens = 400
shared_lines = 5

def split_by_page(pages):
  chunks = []

  for page in pages:
    if page["text"].strip() != "":
      chunk = {
        "report": page["report"],
        "page": page["page"],
        "text": page["text"],
      }
      chunks.append(chunk)

  return chunks

def has_letters(line):
  for character in line:
    if character.isalpha():
      return True

  return False

def get_useful_lines(text):
  useful_lines = []

  for line in text.splitlines():
    if has_letters(line):
      useful_lines.append(line)

  return useful_lines

def split_lines(lines):
  parts = []
  current_lines = []
  current_tokens = 0

  for line in lines:
    line_tokens = count_tokens(line)

    if current_tokens + line_tokens > max_tokens:
      part = "\n".join(current_lines)
      parts.append(part)

      current_lines = get_useful_lines(part)[-shared_lines:]
      current_tokens = count_tokens("\n".join(current_lines))

    current_lines.append(line)
    current_tokens = current_tokens + line_tokens

  parts.append("\n".join(current_lines))

  return parts

def split_by_size(pages):
  chunks = []
  shared = []
  previous_report = ""

  for page in pages:
    if page["report"] != previous_report:
      shared = []

    if page["text"].strip() != "":
      lines = shared + page["text"].splitlines()

      for part in split_lines(lines):
        chunk = {
          "report": page["report"],
          "page": page["page"],
          "text": part,
        }
        chunks.append(chunk)

    shared = get_useful_lines(page["text"])[-shared_lines:]
    previous_report = page["report"]

  return chunks