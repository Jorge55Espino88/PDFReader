import re
from collections import Counter
from PyPDF2 import PdfReader
from typing import List

def extract_text_from_pdf(pdf_file: str) -> List[str]:
    """Abre un archivo PDF y extrae el texto de cada página de forma estructurada."""
    try:
        with open(pdf_file, 'rb') as pdf:
            reader = PdfReader(pdf,strict=False)
            print("Pages to process:", len(reader.pages))
            print("-"*10)

            pdf_text=[page.extract_text()for page in reader.pages if page.extract_text()]
            return pdf_text
    except FileNotFoundError:
        print(f"[ERROR] PDF file '{pdf_file}' not found]")
        return []
    except Exception as e:
        print(f"[Error]: An unexpected error occurred while reading the PDF: {e}")
        return []

def count_words(text_list: List[str]) -> Counter:
    all_words:List[str]=[]
    count_chars:int = 0
    for text in text_list:
        count_chars+=len(text)
        split_text:list[str]=re.split(r'\s+|[,:?!.-]\s*',text.lower())

        all_words+=[word for word in split_text if word]

    print(f"Total characters in PDF (with spaces/signs): {count_chars}")
    print(f"Total words in PDF: {len(all_words)}")
    print("-" * 10)

    return Counter(all_words)


def main():
    # Intentamos extraer el texto del PDF de prueba
    extracted_text:List[str] = extract_text_from_pdf("sample.pdf")

    # Si el archivo no existía o estaba vacío, detenemos la ejecución limpiamente
    if not extracted_text:
        print("[System]: Process aborted due to missing or empty source file.")
        return

    counter:Counter = count_words(text_list=extracted_text)

    print("--- Top 5 Most Common Words ---")
    for word,mention in counter.most_common(5):
        print(f"{word:10}: {mention} times")


if __name__ == '__main__':
    main()