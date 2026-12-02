from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
def build_text_classifier():
 return Pipeline([("tfidf",TfidfVectorizer(ngram_range=(1,2),max_features=100000)),("classifier",LinearSVC())])
