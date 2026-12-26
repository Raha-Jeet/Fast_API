from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel
app=FastAPI()
notes = [
    {
        "id": 1,
        "term": "Variable",
        "definition": "A name that stores a value.",
        "js_equivalent": "let / const",
        "tags": ["python", "basics"],
        "learned": True
    },
    {
        "id": 2,
        "term": "Data Types",
        "definition": "Define the type of value a variable can store.",
        "js_equivalent": "Number, String, Boolean",
        "tags": ["python", "data-types"],
        "learned": True
    },
    {
        "id": 3,
        "term": "List",
        "definition": "An ordered and mutable collection of elements.",
        "js_equivalent": "Array",
        "tags": ["python", "collections"],
        "learned": True
    },
    {
        "id": 4,
        "term": "Tuple",
        "definition": "An ordered and immutable collection of elements.",
        "js_equivalent": "No direct equivalent",
        "tags": ["python", "collections"],
        "learned": False
    },
    {
        "id": 5,
        "term": "Dictionary",
        "definition": "A collection of key-value pairs.",
        "js_equivalent": "Object",
        "tags": ["python", "collections"],
        "learned": False
    },
    {
        "id": 6,
        "term": "Function",
        "definition": "A reusable block of code that performs a specific task.",
        "js_equivalent": "function",
        "tags": ["python", "functions"],
        "learned": False
    }
]
@app.get("/")
def root():
  return {"message":"Learning Notebook api running"}

@app.get("/terms")
def get_terms(tag: str |None = None , q:str |None = None):
  result = []
  for note in notes:
    if tag and tag not in note["tags"]:
      continue
    if q and q.lower() not in note["term"].lower():
      continue
    result.append(note)
  return result

 

@app.get("/terms/{term_id}")
def get_term(term_id:int):
  for note in notes:
    if note["id"]==term_id:
      return note 
  return "Item not found 404"

class Note(BaseModel):
  term: str
  definition: str
  js_equivalent: str | None =None
  tags: list[str]  = []
  learned: bool = False

class NoteUpdate(BaseModel):
  term: str | None =None
  definition: str | None =None
  js_equivalent: str | None =None
  tags: list[str]  | None =None
  learned: bool | None =None





@app.post("/terms",status_code=201)
def add_term(note:Note):
  new_id=1
  for existing in notes:
    if existing["id"]>=new_id:
      new_id=existing["id"]+1
  new_note={"id": new_id}
  new_note.update(note)
  notes.append(new_note )
  return new_note

@app.patch("/terms/{term_id}")
def update_term(term_id:int , changes: NoteUpdate):
  for note in notes: 
    if note["id"]==term_id:
      note.update(changes.model_dump(exclude_unset=True))

@app.delete("/terms/{term_id}", status_code=204)
def delete_note(term_id: int):
    for note in notes:
        if note["id"] == term_id:
            notes.remove(note)
            return

app.get("/stat")
def get_stat():
  learned= 0 
  by_tag={}
  for note in notes:
    if note["learned"]:
      learned +=1
    for tag in notes["tags"]:
      by_tag[tag]=by_tag.get(tag,0)+1
  return {"total":len(notes),"learned":learned ,"by_tag":by_tag}

