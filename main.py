from fastapi import FastAPI

app = FastAPI(title="Serviciu de demonstatie", version="1.0.0")

@app.get("/")
def radacina():
	return {"mesaj": "Salut! Serverul merge"}
