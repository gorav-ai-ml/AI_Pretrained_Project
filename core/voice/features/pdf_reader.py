
from PyPDF2 import PdfReader
import os
import re


class PDFReader:

    def read_pdf(
        self,
        file_path,
        start_page=1,
        end_page=None,
        max_characters=20000
    ):

        try:

            if not os.path.exists(file_path):
                return "PDF file nahi mili."

            if not file_path.lower().endswith(".pdf"):
                return "Ye PDF file nahi hai."

            reader = PdfReader(file_path)
            total_pages = len(reader.pages)

            if total_pages == 0:
                return "PDF khali hai."

            if end_page is None:
                end_page = total_pages

            if (
                start_page < 1
                or end_page > total_pages
                or start_page > end_page
            ):
                return (
                    f"Invalid page range. "
                    f"Total pages: {total_pages}"
                )

            extracted_text = []
            total_characters = 0

            for page_number in range(start_page - 1, end_page):

                page_text = (
                    reader.pages[page_number].extract_text() or ""
                )

                if not page_text.strip():
                    continue

                remaining = max_characters - total_characters

                if remaining <= 0:
                    break

                page_text = page_text[:remaining]

                extracted_text.append(
                    f"Page {page_number + 1}:\n{page_text}"
                )

                total_characters += len(page_text)

            if not extracted_text:
                return (
                    "PDF se readable text nahi mila. "
                    "Ye scanned PDF ho sakti hai."
                )

            return (
                f"PDF Total Pages: {total_pages}\n\n"
                + "\n\n".join(extracted_text)
            )

        except Exception as error:
            return f"PDF error: {error}"

    def get_relevant_chunks(
        self,
        pdf_text,
        question,
        chunk_size=1500,
        max_chunks=4
    ):

        if not pdf_text or not question:
            return ""

        words = set(
            re.findall(r"\w+", question.lower())
        )

        chunks = [
            pdf_text[i:i + chunk_size]
            for i in range(0, len(pdf_text), chunk_size)
        ]

        scored = []

        for index, chunk in enumerate(chunks):

            chunk_words = set(
                re.findall(r"\w+", chunk.lower())
            )

            score = len(words.intersection(chunk_words))

            scored.append((score, index, chunk))

        scored.sort(
            key=lambda item: item[0],
            reverse=True
        )

        selected = [
            item[2]
            for item in scored[:max_chunks]
            if item[0] > 0
        ]

        if not selected:
            return pdf_text[:chunk_size]

        return "\n\n".join(selected)
