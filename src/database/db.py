import sqlite3,json
from src.utils.config import ROOT,ensure_directories
DB=ROOT/"researchlens.db"
def connect():
 ensure_directories(); c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c
def init_db():
 with connect() as c: c.execute("CREATE TABLE IF NOT EXISTS papers(id INTEGER PRIMARY KEY,filename TEXT,title TEXT,author TEXT,page_count INTEGER,text TEXT,pages_json TEXT,status TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
def save_paper(p):
 with connect() as c: c.execute("INSERT INTO papers(filename,title,author,page_count,text,pages_json,status) VALUES(?,?,?,?,?,?,?)",(p["filename"],p["title"],p["author"],p["page_count"],p["text"],json.dumps(p["pages"]),p["status"]))
def list_papers():
 with connect() as c: rows=c.execute("SELECT * FROM papers ORDER BY id DESC").fetchall()
 result=[]
 for row in rows:
  p=dict(row); p["pages"]=json.loads(p.pop("pages_json")); result.append(p)
 return result
