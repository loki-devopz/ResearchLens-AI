from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.data_processing.text_cleaning import chunk_pages
def search_chunks(papers,query,top_k=5):
 records=[{"filename":p["filename"],**chunk} for p in papers for chunk in chunk_pages(p.get("pages",[]))]
 if not records: return []
 try: matrix=TfidfVectorizer(ngram_range=(1,2),max_features=50000,stop_words="english").fit_transform([r["text"] for r in records]+[query])
 except ValueError: return []
 scores=cosine_similarity(matrix[-1],matrix[:-1]).ravel(); ranked=scores.argsort()[::-1][:top_k]
 return [{**records[i],"score":float(scores[i])} for i in ranked if scores[i]>0]
