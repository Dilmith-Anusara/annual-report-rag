import pymupdf

pdf_path = "data/pdfs/AMD_2022_10K.pdf"
report = pymupdf.open(pdf_path)

number_of_pages = len(report)
print("Number of pages:", number_of_pages)

for page_number in range(number_of_pages):
  page = report[page_number]
  page_text = page.get_text()
  print("Page", page_number + 1, "has", len(page_text), "characters")
 
