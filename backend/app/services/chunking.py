def chunk_text(
    pages,
    chunk_size=1000,
    chunk_overlap=200
):

    chunks = []

    chunk_index = 0

    for page in pages:

        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            content = text[start:end]

            if content.strip():

                chunks.append({

                    "chunk_index": chunk_index,

                    "page_number": page["page_number"],

                    "text": content.strip()

                })

                chunk_index += 1

            start += (
                chunk_size -
                chunk_overlap
            )

    return chunks
