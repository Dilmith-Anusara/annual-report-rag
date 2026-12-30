from gemini import ask_gemini

instructions = """You help people search company annual reports.
Write the words that are most likely to be on the page that answers the question.
Use the names of financial statements, tables, sections and line items.
Keep the company name and the year.
If the question does not name a company, do not add a company name.
Do not answer the question. Write one line of at most 30 words.

Question: """

def make_prompt(question, company):
  return instructions + question + "\nCompany: " + company

def rewrite_question(question, company, client):
  return ask_gemini(make_prompt(question, company), client)
