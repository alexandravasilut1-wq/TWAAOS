from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Serviciu de demonstatie", version="1.0.0")

# Model
class Produs(BaseModel):
	id: int
	nume: str
	pret: float
	stoc: int=0

# Baza de date
inventar: list[Produs] = []

# Get all
@app.get("/produse/{produs_id}")
def obtine_produs(produs_id: int):
	for produs in inventar:
		if produs.id == produs_id:
			return produs
	raise HTTPException(
		status_code=404,
		detail=f"Produsul cu ID-ul {produs_id} nu a fost gasit"
	)

# POST
@app.post("/produse", status_code=201)
def adauga_produs(produs: Produs):
	inventar.append(produs)
	return produs

# Delete
@app.delete("/produse/{produs_id}")
def sterge_produs(produs_id: int):
	for i, produs in enumerate(inventar):
		if produs.id == produs_id:
			inventar.pop(i)
			return {"mesaj": f"Produs {produs_id} a fost sters"}

	raise HTTPException(
		status_code=404,
		detail=f"Produsul {produs_id} nu exista"
	)

# Update (extra lab2)
@app.put("/produse/{produs_id}")
def actualizeaza_produs(produs_id: int, produs_nou: Produs):
	for i, produs in enumerate(inventar):
		inventar[i] = produs_nou
		return produs_nou

	raise HTTPException(
		status_code=404,
		detail=f"Produsul {produs_id} nu exista"
	)

# Salvate (extra lab2)
@app.get("/produse/all")
def toate_produsele(stoc_minim: int = 0):
	return [p for p in inventar if p.stoc >= stoc_minim]










# Get by id
@app.get("/produse/{produs_id}")
def obtine_utilizator(produs_id: int):
	for produs in inventar:
		if produs.id == produs_id:
			return produs
	raise HTTPException(
		status_code=404,
		detail=f"Produsul cu ID0ul {produs_id} nu a fost gresit"
	)