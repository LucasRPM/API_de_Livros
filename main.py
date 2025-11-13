#API de Livros

# GET, POST, PUT, DELETE
# GET - Buscar os dados dos livros
# POST Adicionar novos livros
# PUT - Atualizar informações dos livros
# DELETE - Deletar informações dos livros

#CRUD
# Create - POST
# Read - GET
# Update - PUT
# Delete - DELETE

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

"""dicionario = {
    1: {"nome_livro": "O Senhor dos Anéis", "autor_livro": "J.R.R. Tolkien", "ano_livro": 1954},
    2: {"nome_livro": "1984", "autor_livro": "George Orwell", "ano_livro": 1949},
    3: {"nome_livro": "Dom Quixote", "autor_livro": "Miguel de Cervantes", "ano_livro": 1605},
}"""

dicionario = {}
class Livro(BaseModel):
    nome_livro: str
    autor_livro: str
    ano_livro: int

@app.get("/livros")
def get_livros():
    if not dicionario:
        return {"message": "Não existe nenhum livro."}
    else:
        return {"livros": dicionario}


# id do livro
# nome do livro
# autor do livro
# ano de lançamento do livro

@app.post("/adiciona")
def post_livros(id_livro: int, livro: Livro):
    if id_livro in dicionario:
        raise HTTPException(status_code=400, detail="Livro já existe.")
    else:
        dicionario[id_livro] = livro.dict()
        return {"message": "Livro adicionado com sucesso."}
    
@app.put("/atualiza/{id_livro}")
def put_livros(id_livro: int, livro: Livro):
    meu_livro = dicionario.get(id_livro)
    if not meu_livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        dicionario[id_livro] = livro.dict()
        return {"message": "Livro atualizado com sucesso."}
    
@app.delete("/deleta/{id_livro}")
def delete_livros(id_livro: int):
    if id_livro not in dicionario:
        raise HTTPException(status_code=404, detail="Livro não encontrado.")
    else:
        del dicionario[id_livro]
        return {"message": "Livro deletado com sucesso."}