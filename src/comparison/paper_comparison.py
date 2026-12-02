from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def compare_texts(text_a,text_b):
 x=TfidfVectorizer(stop_words="english").fit_transform([text_a,text_b]); return float(cosine_similarity(x[0],x[1])[0,0])
