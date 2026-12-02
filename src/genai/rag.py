def answer_from_chunks(question,chunks):
 if not chunks: return {"answer":"I could not find relevant evidence in the uploaded papers. Try a more specific question or upload a relevant paper.","sources":[]}
 best=chunks[:3]; answer="I found these potentially relevant passages. This local baseline does not synthesize a generative answer; review the cited excerpts to verify the response.\n\n"+"\n\n".join("- "+x["text"] for x in best)
 return {"answer":answer,"sources":[{"filename":x["filename"],"page":x["page"],"score":x["score"],"text":x["text"]} for x in best]}
