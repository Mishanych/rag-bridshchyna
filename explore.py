import pypdf

file_path = "data/Zbirnyk Bridshchyna-kraj_#15_2024_site..pdf"

with pypdf.PdfReader(file_path) as reader:
    for page_number in (40, 41, 100):
        print(f"===== PDF page {page_number} =====")
        print(reader.pages[page_number - 1].extract_text())