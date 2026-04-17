from fastapi import FastAPI

app = FastAPI()

# Nosso "Banco de Dados" temporário (um inventário que começa só com a pistola)
inventario = [
    {"id": 1, "nome": "Glock-18"}
]

# 1. READ (Ler) -> GET
@app.get("/armas")
def listar_armas():
    return inventario

# 2. CREATE (Criar/Comprar) -> POST
@app.post("/armas/{nova_arma}")
def comprar_arma(nova_arma: str):
    # Calcula o próximo ID disponível
    novo_id = len(inventario) + 1 
    
    # Adiciona a arma nova na nossa lista
    inventario.append({"id": novo_id, "nome": nova_arma}) 
    return {"status": f"Você comprou uma {nova_arma}!"}

# 3. DELETE (Deletar/Dropar) -> DELETE
@app.delete("/armas/{id_arma}")
def dropar_arma(id_arma: int):
    # Procura a arma pelo ID e remove da lista
    for item in inventario:
        if item["id"] == id_arma:
            inventario.remove(item)
            return {"status": f"Arma {id_arma} dropada no chão."}
            
    return {"erro": "Você não tem nenhuma arma com esse ID."}