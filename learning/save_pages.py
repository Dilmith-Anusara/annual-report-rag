import pymupdf
from page_reader import read_page

report_name = "AMD_2022_10K"
pdf_path = "data/pdfs/" + report_name + ".pdf"
report = pymupdf.open(pdf_path)

all_pages = []

for page_number in range(len(report)):
  page = report[page_number]

  page_info = {
    "report": report_name,
    "page": page_number + 1,
    "text": read_page(page),
  }
  all_pages.append(page_info)

print("Pages collected", len(all_pages))

example = all_pages[11]
print("Report:", example["report"])
print("Page:", example["page"])