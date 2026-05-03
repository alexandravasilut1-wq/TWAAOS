from fastapi import FastAPI

app = FastAPI(title="Serviciu de demonstatie", version="1.0.0")

# ROOT
@app.get("/")
def radacina():
	return {"mesaj": "Salut! Serverul merge"}

# PATH PARAMETER
@app.get("/utilizatori/{user_id}")
def obtine_utilizatoru(user_id: int):
	return {
		"id"; user_id,
		"mesaj": f"Utilizatorul cu ID-ul {user_id}"
	}

#QUERY PARAMETERS
@app.get("/produse")
def lista_produse(pagina: int = 1, per_pagina: int = 10):
	return {
		"pagina": pagina,
		"per_pagina": per_pagina,
		"mesaj": f"Returneaza produsele de pe pagina {pagina}"
	}