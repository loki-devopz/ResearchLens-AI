import re
from collections import Counter
STOP=set("a an the and or but if then of to in on for with by from as is are was were be been being this that these those it its we our their they them can could may might will would should into about over under between within using use used based show shows".split())
def tokenize(text): return re.findall(r"\b[a-zA-Z][a-zA-Z-]{2,}\b",text.lower())
def extract_keywords(text,top_n=20): return [{"keyword":w,"frequency":n} for w,n in Counter(t for t in tokenize(text) if t not in STOP).most_common(top_n)]
def text_statistics(text):
 words=re.findall(r"\b\w+\b",text); return {"characters":len(text),"words":len(words),"sentences":len(re.findall(r"[.!?]+",text)),"unique_words":len(set(w.lower() for w in words))}
