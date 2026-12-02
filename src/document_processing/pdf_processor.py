import fitz
def process_pdf(content: bytes, filename: str) -> dict:
 if not content.startswith(b"%PDF"): raise ValueError("File is not a valid PDF.")
 try: doc=fitz.open(stream=content,filetype="pdf")
 except Exception as exc: raise ValueError(f"Could not open PDF: {exc}") from exc
 if doc.is_encrypted: doc.close(); raise ValueError("Password-protected PDFs are unsupported.")
 pages=[{"page":i+1,"text":p.get_text("text").strip()} for i,p in enumerate(doc) if p.get_text("text").strip()]
 meta=doc.metadata or {}; count=doc.page_count; doc.close(); text="\n\n".join(p["text"] for p in pages)
 if len(text)<40: raise ValueError("Little/no text extracted; this may be a scanned PDF requiring OCR.")
 return {"filename":filename,"title":meta.get("title") or filename,"author":meta.get("author") or "Unknown","page_count":count,"pages":pages,"text":text,"status":"processed"}
