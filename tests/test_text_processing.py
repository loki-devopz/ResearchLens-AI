from src.data_processing.text_cleaning import clean_text,chunk_pages
from src.nlp.analysis import text_statistics,extract_keywords
def test_clean(): assert clean_text("hello   world")=="hello world"
def test_chunks_keep_page(): assert all(x["page"]==3 for x in chunk_pages([{"page":3,"text":"abc "*100}],40,5))
def test_stats(): assert text_statistics("AI models learn.")["words"]==3
def test_keywords(): assert extract_keywords("transformer transformer model",1)[0]["keyword"]=="transformer"
