from db import Veiculos, Session
from sqlalchemy import select


#FUNCOES CRUD VEICULOS


#CRIAR
def criar_veiculo(modelo, ano, placa):
    session = Session()
    
    try:
        novo_veiculo = Veiculos(
            modelo = modelo,
            ano = ano,
            placa = placa
        )

        session.add(novo_veiculo)
        session.commit()

        return novo_veiculo
    
    finally:
        session.close()



#LISTAR
def listar_veiculos():

    session = Session()

    try:
        stmt = select(Veiculos)

        carros = session.scalars(stmt).all()

        return carros

    finally:
        session.close()



#ATUALIZAR
def atualizar_veiculo(id, modelo=None, ano=None, placa=None):
    session = Session()

    try:
        veiculo = session.get(Veiculos, id)
        

        session.commit()

        if not veiculo:
            print("Veiculo não encontrado")
            return
        
        if modelo:
            veiculo.modelo = modelo
        
        if ano:
            veiculo.ano = ano
        
        if placa:
            veiculo.placa = placa

        session.commit()

        print("Atualizado com sucesso!")

    except Exception as erro:
        session.rollback()
        print(f"Erro: {erro}")

    finally:
        session.close()


#EXCLUIR
def excluir_veiculo(id):
    session = Session()

    try:
        veiculo = session.get(Veiculos, id)

        session.delete(veiculo)

        session.commit()

    finally:
        session.close()





#FUNÇÕES A COLOCAR
#BUSCAR POR PLACA
def buscar_veiculo(placa):
    session = Session()

    try:
        stmt = select(Veiculos).where(Veiculos.placa == placa)

        veiculo = session.scalars(stmt).first()

        return veiculo

    finally:
        session.close()
