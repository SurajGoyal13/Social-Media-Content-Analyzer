import pymupdf


def extract_pdf_text(file_path):
    document = pymupdf.open(file_path)
    pages = []

    for page_number, page in enumerate(document, start=1):
        blocks = page.get_text("blocks")

        blocks = sorted(
            blocks,
            key=lambda block: (block[1], block[0])
        )

        page_parts = []

        for block in blocks:
            text = block[4].strip()

            if text:
                page_parts.append(text)

        page_text = "\n\n".join(page_parts)

        pages.append({
            "page": page_number,
            "text": page_text,
            "blocks": blocks
        })

    document.close()

    return pages