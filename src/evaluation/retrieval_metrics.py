def precision_at_k(relevant_ids,ranked_ids,k):
 if k<=0: raise ValueError("k must be positive")
 relevant=set(relevant_ids); return sum(x in relevant for x in ranked_ids[:k])/k
def recall_at_k(relevant_ids,ranked_ids,k):
 relevant=set(relevant_ids); return sum(x in relevant for x in ranked_ids[:k])/len(relevant) if relevant else 0.0
