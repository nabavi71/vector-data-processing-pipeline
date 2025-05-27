

class TextChunker:

    def __init__(self, chunk_size, overlap):

        self.chunk_size = 200
        self.overlap = 100
        self.min_chars = 50



    def spilt_to_paragraph(self, text):

        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        return paragraphs


    def merge_short_paragraph(self,paragraphs):

        merged=[]
        buffer=""
        for para in paragraphs:
            if len(buffer + "\n\n" + para) < self.min_chars:
                buffer += "\n\n" + para
            else:
                if buffer:
                    merged.append(buffer.strip())
                buffer = para

            if buffer:
                merged.append(buffer.strip())
            return merged



    def chunk_paragraph(self, document):
        paragraphs = self.spilt_to_paragraph(document)
        merged_paragraphs = self.merge_short_paragraph(paragraphs=paragraphs)

        if not merged_paragraphs:
            return None

        full_text = "\n\n".join(merged_paragraphs)
        text_length = len(full_text)

        chunks = []
        start = 0
        chunk_size = self.chunk_size
        chunk_overlap = self.overlap
        while start < text_length:
            end = min(start + chunk_size, text_length)
            chunk = full_text[start:end]
            chunks.append({
                "text": chunk,
                "start": start,
                "end": end
            })
            start += chunk_size - chunk_overlap

        return chunks


