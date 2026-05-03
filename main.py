from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Serviciu de demonstatie", version="1.0.0")

# ROOT
@app.get("/")
def radacina():
	return {"mesaj": "Salut! Serverul merge"}

# PATH PARAMETER
@app.get("/utilizatori/{user_id}")
def obtine_utilizator(user_id: int):
	return {"mesaj": f"Utilizatorul cu ID-ul {user_id}"}

#QUERY PARAMETERS
@app.get("/produse")
def lista_produse(pagina: int = 1, per_pagina: int = 10):
	return {
		"pagina": pagina,
		"per_pagina": per_pagina,
		"mesaj": f"Returneaza produsele de pe pagina {pagina}"
	}

# Model
class Produs(BaseModel):
	id: int
	nume: str
	pret: float
	stoc: int=0
	descriere: str | None=None

# Post
@app.post("/produse")
def creeaza_produse(produs: Produs):
	return {
		"mesaj": "Produs creat",
		"produs": produs
	}