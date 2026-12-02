import streamlit as st
from src.database.db import init_db, list_papers, save_paper
from src.document_processing.pdf_processor import process_pdf
from src.nlp.analysis import extract_keywords, text_statistics
from src.retrieval.semantic_search import search_chunks
from src.genai.rag import answer_from_chunks
from src.utils.config import ensure_directories

st.set_page_config(page_title="ResearchLens AI", page_icon="📚", layout="wide")
ensure_directories(); init_db()
st.sidebar.title("📚 ResearchLens AI")
page=st.sidebar.radio("Navigation",["Dashboard","Upload Papers","NLP Analysis","Semantic Search","AI Research Assistant","Paper Comparison","About"])
papers=list_papers()
if page=="Dashboard":
 st.title("ResearchLens AI"); st.write("Research paper analyzer and knowledge discovery workspace.")
 a,b,c=st.columns(3); a.metric("Papers",len(papers)); b.metric("Processed",sum(p["status"]=="processed" for p in papers)); c.metric("Pages",sum(p["page_count"] for p in papers))
 if papers: st.dataframe([{k:p[k] for k in ("filename","title","author","page_count","status","created_at")} for p in papers],use_container_width=True)
 else: st.info("Upload academic PDFs to get started.")
elif page=="Upload Papers":
 st.title("Upload Research Papers"); uploads=st.file_uploader("Choose PDF files",type=["pdf"],accept_multiple_files=True)
 if uploads and st.button("Process PDFs"):
  bar=st.progress(0)
  for i,f in enumerate(uploads):
   try:
    result=process_pdf(f.getvalue(),f.name); save_paper(result); st.success(f"{f.name}: {result['page_count']} pages extracted")
   except Exception as e: st.error(f"{f.name}: {e}")
   bar.progress((i+1)/len(uploads))
  st.rerun()
 st.caption("Scanned PDFs require OCR; OCR is not included in this starter version.")
elif page=="NLP Analysis":
 st.title("NLP Analysis")
 if not papers: st.info("Upload papers first.")
 else:
  p=st.selectbox("Paper",papers,format_func=lambda x:x["filename"]); cols=st.columns(4)
  for col,(k,v) in zip(cols,text_statistics(p["text"]).items()): col.metric(k.replace("_"," ").title(),v)
  st.dataframe(extract_keywords(p["text"]),use_container_width=True)
elif page in ("Semantic Search","AI Research Assistant"):
 st.title(page)
 if not papers: st.info("Upload papers first.")
 else:
  q=st.text_input("Enter a question or research topic"); k=st.slider("Evidence passages",1,10,5)
  if st.button("Search" if page=="Semantic Search" else "Answer",disabled=not q.strip()):
   results=search_chunks(papers,q,k)
   if page=="AI Research Assistant":
    answer=answer_from_chunks(q,results); st.write(answer["answer"])
    for s in answer["sources"]: st.caption(f"{s['filename']} — page {s['page']}")
   else:
    for r in results:
     with st.expander(f"{r['filename']} · page {r['page']} · score {r['score']:.3f}"): st.write(r["text"])
elif page=="Paper Comparison":
 st.title("Paper Comparison")
 if len(papers)<2: st.info("Upload at least two papers.")
 else:
  selected=st.multiselect("Select papers",papers,default=papers[:2],format_func=lambda x:x["filename"])
  for p in selected:
   with st.expander(p["filename"]): st.write(p["text"][:6000])
  st.caption("This baseline shows source content; structured AI comparisons are a future extension.")
else:
 st.title("About ResearchLens AI"); st.write("Local-first PDF extraction, SQLite library, NLP statistics, TF-IDF passage retrieval and evidence-linked Q&A.")
 st.warning("Retrieval currently uses TF-IDF, not transformer embeddings. No LLM is called in the local answer mode. See README for limitations and next steps.")
