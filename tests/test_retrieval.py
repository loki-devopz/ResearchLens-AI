from src.retrieval.semantic_search import search_chunks
def test_search_keeps_page():
 p=[{"filename":"x.pdf","pages":[{"page":7,"text":"transformer attention contextual language model"}]}]; r=search_chunks(p,"transformer attention"); assert r and r[0]["page"]==7
