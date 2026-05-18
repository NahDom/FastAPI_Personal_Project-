from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

# uso de decoradores
posts: list[dict] = [
    {
        "id": 1,
        "author": "Nahuel",
        "title": "First Blog",
        "content": "FastAPI using this marvelous backend restapi",
        "date_posted": "May 17, 2026"
    }
]
""" actualizo la ruta para el html para que sea pagina en lugar de json """
""" FastAPI permite apilar decoradores en las funciones...interesante """
@app.get("/", response_class=HTMLResponse, include_in_schema=False) # inclusive puede ocultar la capa de la URL para que el usuario no deba verla o permitir consumo por otro lado
@app.get("/posts", response_class=HTMLResponse) # decoradores apilados dando puntero a la misma URL
def home():
    return f"<h1>{posts[0]['content']}<h1>"

@app.get("/api/posts")
def get_posts():
    return posts