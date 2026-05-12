#inputs pras funcoes relacionada ao cadastramento de veiculos

def coletar_dados_veiculo():
    while True:
        try:
            modelo = input("Modelo: ")
            ano = input("Ano: ")
            placa = input("Placa: ")

            return {
                "modelo" : modelo,
                "ano" : ano,
                "placa" : placa
            }

        
        except ValueError:
            print("Erro: digite um número válido no valor da manutenção.")



def coletar_dados_veiculo_atualizado():
    print(f"{"-" * 5} ATUALIZAR VEICULO {"-" * 5}")
    while True:
        try:
            id = int(input("Id do Veiculo: "))
            modelo = input("Modelo: ")
            ano = int(input("Ano: "))
            placa = input("Placa: ")


            return {
                "id" : id,
                "modelo" : modelo,
                "ano" : ano,
                "placa" : placa
            }
        
        except ValueError:
            print("Apenas valores pedidos!")