from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
def cluster_documents(texts,n_clusters=3):
 if len(texts)<n_clusters or n_clusters<2: raise ValueError("Need at least n_clusters documents and n_clusters >= 2")
 v=TfidfVectorizer(stop_words="english",max_features=20000); x=v.fit_transform(texts); m=KMeans(n_clusters=n_clusters,random_state=42,n_init=10); labels=m.fit_predict(x); terms=v.get_feature_names_out()
 return labels.tolist(),{i:[terms[j] for j in center.argsort()[-8:][::-1]] for i,center in enumerate(m.cluster_centers_)}
