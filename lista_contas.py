# 1. Elaborar um programa que exiba inicialmente o menu inicial apresentado a seguir:
# 1. Incluir Conta
# 2. Listar Contas
# 3. Listar Contas em Ordem
# 4. Pesquisar Conta
# 5. Excluir Conta
# 6. Finalizar
import json

LISTA = "contas.json"

def carregar_contas():
   try:
      with open(LISTA, 'r') as arquivo:
         return json.load(arquivo)
   except FileNotFoundError:
      return[]
   
def salvar_contas(lista_de_contas):
   with open(LISTA, 'w') as arquivo:
      json.dump(lista_de_contas, arquivo, indent=4)
      print("Dados salvo com sucesso!")

contas = carregar_contas()

while True:
    print("1. Incluir Contas: ")
    print("2. Listar Contas: ")
    print("3. Listar Contas em Ordem: ")
    print("4. Pesquisar Conta: ")
    print("5. Excluir Conta")
    print("6. Finalizar")
    print()

    escolha = int(input("Escolha uma das opções acima: "))

    if escolha == 1:
        nome_da_conta = input("Qual conta você deseja incluir: ")
        valor = float(input("Qual o valor da conta cadastrada? "))
        nova_conta = {'nome': nome_da_conta, 'valor': valor}

        contas.append(nova_conta)
        print("Conta adicionada com sucesso!")
        print()

    elif escolha == 2:
        if not contas:
            print("Nenhuma conta cadastrada")
        else:
         print("---- Lista de Contas ---")
         for conta in contas:
            print(f"Conta: {conta['nome']} - Valor: {conta['valor']:.2f}")

    elif escolha == 3:
       contas_ordenadas = sorted(contas, key=lambda conta: conta['nome'])

       print("--- Contas em Ordem Alfabética ---")
       for conta in contas_ordenadas:
          print(f"Conta: {conta['nome']} - Valor: {conta['valor']:.2f}")

    elif escolha == 4:
        procura = input("O que você esta procurando: ")
        encontrada = False

        for conta in contas:
            if conta['nome'] in procura:
                print(f"O item {procura} foi encontrado na lista - Valor:{conta['valor']:.2f}")
                encontrada = True
                break

        if not encontrada:
            print(f"O item {procura} não foi encontrado na lista")

    elif escolha == 5:
       excluir_nome = input("Qual item você deseja excluir? ")
       item_encontrado = None

       for conta in contas:
          if conta['nome'] == excluir_nome:
             item_encontrado = conta
             break
          

       if item_encontrado:
             contas.remove(item_encontrado)
             print("Conta excluída com sucesso!")
       else:
             print("Conta não encontrada.")
          

    elif escolha == 6:
        salvar_contas(contas)
        break
         


