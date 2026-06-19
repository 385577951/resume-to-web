import fitz  # PyMuPDF
from docx import Document
import io

class DocumentParser:
    @staticmethod
    def parse(file_bytes: bytes, filename: str) -> str:
        if filename.endswith('.pdf'):
            return DocumentParser._parse_pdf(file_bytes)
        elif filename.endswith('.docx'):
            return DocumentParser._parse_docx(file_bytes)
        else:
            return file_bytes.decode('utf-8', errors='ignore')

    @staticmethod
    def _parse_pdf(file_bytes: bytes) -> str:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    @staticmethod
    def _parse_docx(file_bytes: bytes) -> str:
        doc = Document(io.BytesIO(file_bytes))
        return "\n".join([para.text for para in doc.paragraphs])
