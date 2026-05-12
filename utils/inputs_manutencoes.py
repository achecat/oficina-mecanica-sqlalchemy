#INPUTS PARA MANUTENCOES


def coletar_dados_manutencao():
    while True:
        try:
            id_carro = int(input("Digite o Indice do veiculo: "))
            manutencao = input("Manutenção a fazer: ")
            valor_manutencao = float(input("Valor da manutenção: "))

            return {
                "id_carro" : id_carro,
                "manutencao" : manutencao,
                "valor_manutencao" : valor_manutencao,
            }

        
        except ValueError:
            print("Erro: digite um número válido no valor da manutenção.")
