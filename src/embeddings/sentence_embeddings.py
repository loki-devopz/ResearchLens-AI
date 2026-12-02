def embed_texts(texts,model_name="sentence-transformers/all-MiniLM-L6-v2"):
 from sentence_transformers import SentenceTransformer
 model=SentenceTransformer(model_name,device="cpu"); return model.encode(texts,normalize_embeddings=True,show_progress_bar=False)
