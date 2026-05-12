from db import Manutencoes, Session
from sqlalchemy import select


#FUNCOES CRUD MANUTENCOES


# REGISTRAR MANUTENÇÃO
def registrar_manutencao(id_carro, manutencao, valor_manutencao):
    session = Session()
    
    try:
        nova_manutencao = Manutencoes(
            id_carro = id_carro,
            manutencao =  manutencao,
            valor_manutencao = valor_manutencao
        )

        session.add(nova_manutencao)
        session.commit()

        return nova_manutencao

    finally:
        session.close()



# LISTAR
def listar_manutencoes():
    session = Session()

    try:
        stmt = select(Manutencoes)
        
        manutencoes = session.scalars(stmt).all()

        return manutencoes


    finally:
        session.close()





#FUNÇÕES A COLOCAR
#lista manutencoes por id
def listar_manutencoes_id(carro_id):
    session = Session()

    try:
        stmt = select(Manutencoes).where(Manutencoes.id_carro == carro_id)
        
        manutencoes = session.scalars(stmt).all

        return manutencoes


    finally:
        session.close()