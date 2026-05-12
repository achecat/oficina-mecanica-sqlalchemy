#-------------------------------------------------------------------------------------------------------------------------

# IMPORT BANCO
from db import init_db

# IMPORT MENU
from utils.servicos_menu import exibir_menu, gap, exibir_modelos, exibir_manutencoes

# IMPORT MANUTENÇÕES
from services.servico_manutencoes import listar_manutencoes, registrar_manutencao
from utils.inputs_manutencoes import coletar_dados_manutencao

# IMPORTS VEÍCULOS
from utils.inputs_veiculos import coletar_dados_veiculo, coletar_dados_veiculo_atualizado
from services.servico_veiculo import criar_veiculo, buscar_veiculo, listar_veiculos, atualizar_veiculo, excluir_veiculo

#-------------------------------------------------------------------------------------------------------------------------

# INICIA BANCO (1 funcao importdada)
if __name__ == "__main__":
    init_db()
    print("Banco iniciado")

#-------------------------------------------------------------------------------------------------------------------------

#APP
while True:
    resposta = exibir_menu()
    

    #CADASTRAR VEÍCULO
    if resposta == 1: 
        dados = coletar_dados_veiculo()
            
        criar_veiculo(**dados) #cria veiculo ja desempacotando a coleta
        
        gap(30) #espaço pra identação no terminal

        veiculos = listar_veiculos()

        for v in veiculos:
            gap(10)
            exibir_modelos(v) 

        gap(30)
        
    #------------------------------------------------------------------------------------------------

    #LISTAR VEICULOS EM MANUTENÇÃO
    elif resposta == 2:
        veiculos = listar_veiculos()

        for v in veiculos:
            gap(10)
            exibir_modelos(v)

        gap(30)           

    #------------------------------------------------------------------------------------------------

    # ATULIZAR VEÍCULO
    elif resposta == 3: 
        dados = coletar_dados_veiculo_atualizado()

        atualizar_veiculo(**dados)

        veiculos = listar_veiculos()
        for v in veiculos:
            gap(10)
            exibir_modelos(v)

        gap(30)           

    #------------------------------------------------------------------------------------------------

    # DELETAR VEÍCULO
    elif resposta == 4:
        listar_veiculos() #lista pro user saber o id do veiculo

        id = int(input("Digite o numero do veiculo que queira excluir: "))
        
        excluir_veiculo(id)

        veiculos = listar_veiculos()
        for v in veiculos:
            exibir_modelos(v)
            gap(10)

        gap(30)

    #------------------------------------------------------------------------------------------------

    #REGISTRAR MANUTENÇÃO
    elif resposta == 5:
        veiculos = listar_veiculos() #lista os veiculos para a escolha
        for v in veiculos:
            gap(10)
            exibir_modelos(v)


        gap(30)

        dados = coletar_dados_manutencao() #coleta o veiculo baseado no indice

        registrar_manutencao(**dados) #regista no banco

        gap(30)

        manutencoes = listar_manutencoes()
        for m in manutencoes:
            exibir_manutencoes(m)
            gap(10)
        
        gap(30)
        
    #------------------------------------------------------------------------------------------------

    # VER HISTORICO DE MANUTENÇÃO
    elif resposta == 6: #ver historico de manutencao (adicionar consulta por placa)
        gap(30)

        manutencoes = listar_manutencoes()
        for m in manutencoes:
            exibir_manutencoes(m)
            gap(10)

        gap(30)

    #------------------------------------------------------------------------------------------------

    # ENCERRA O APP
    elif resposta == 7:
        break

    #-------------------------------------------------FIM--------------------------------------------