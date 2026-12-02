import re
def clean_text(text: str) -> str:
 text=text.replace("\x00"," "); text=re.sub(r"[ \t]+"," ",text); return re.sub(r"\n{3,}","\n\n",text).strip()
def chunk_pages(pages: list[dict], max_chars: int=1200, overlap: int=150) -> list[dict]:
 if max_chars<=0 or overlap<0 or overlap>=max_chars: raise ValueError("Require max_chars > overlap >= 0")
 out=[]
 for page in pages:
  t=clean_text(page["text"]); start=0
  while start<len(t):
   end=min(len(t),start+max_chars); piece=t[start:end].strip()
   if piece: out.append({"page":int(page["page"]),"text":piece})
   if end==len(t): break
   start=end-overlap
 return out
