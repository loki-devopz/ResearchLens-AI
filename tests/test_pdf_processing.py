import pytest
from src.document_processing.pdf_processor import process_pdf
def test_reject_non_pdf():
 with pytest.raises(ValueError): process_pdf(b"not a pdf","bad.pdf")
