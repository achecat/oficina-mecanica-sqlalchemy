#exibicao e input menu
def exibir_menu():
    print(f'''{"-" * 20} Sistema de Gerenciamento de Oficina {"-" * 20}
1 - Cadastrar veículo
2 - Listar veículos
3 - Atualizar veículo
4 - Deletar veículo
5 - Registrar manutenção
6 - Ver histórico
7 - Sair
{"-" * 60}''')
    
    
    while True:
        try:
            resposta = int(input("Digite a função: "))
            return resposta

        except ValueError:
            print("Apenas numeros!")
    
    



#PRITNS:
#PRINT DE TRACO E ESPACO
def gap(x):
    return "\n" + "-" * x + "\n"


#PRINT DE MODELOS DE VEICULOS
def exibir_modelos(v):
    return f"{v.id}\nModelo: {v.modelo}\nAno: {v.ano}\nPlaca: {v.placa}"

#PRINT DE MANUTENCOES
def exibir_manutencoes(m):
    return f"{m.id}\nManutenção: {m.manutencao}\nValor cobrado: {m.valor_manutencao}\nCódigo do Veículo: {m.id_carro}"