from pathlib import Path
import pymupdf
from page_reader import read_page
import json

pdf_folder = Path("data/pdfs")
pdf_files = sorted(pdf_folder.glob("*.pdf"))

all_pages = []

for pdf_file in pdf_files:
  report = pymupdf.open(pdf_file)

  for page_number in range(len(report)):

    page = report[page_number]
    
    page_info = {
      "report": pdf_file.stem,
      "page": page_number + 1,
      "text": read_page(page),
    }
    all_pages.append(page_info)

  print("Finished", pdf_file.stem)

print("Pages collected", len(all_pages))

output_file = Path("data/pages.json")

with open(output_file, "w", encoding="utf-8") as file:
  json.dump(all_pages, file, indent=2)

print("Saved to", output_file)