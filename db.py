from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
engine = create_engine("sqlite:///database/oficina.db", echo=True)
Base = declarative_base()

Session = sessionmaker(bind=engine)


class Veiculos(Base):
    __tablename__ = "Veiculos"

    id = Column(Integer, primary_key=True, autoincrement=True)

    modelo = Column(String)
    ano = Column(Integer)
    placa = Column(String)

    def __str__(self):
        return f"{self.modelo} ({self.placa})"

#---------------------------------------------------------------

class Manutencoes(Base):
    __tablename__ = "Manutencoes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_carro = Column(Integer, ForeignKey(Veiculos.id))

    manutencao = Column(String)
    valor_manutencao = Column(Float)



def init_db():
    Base.metadata.create_all(bind=engine)

