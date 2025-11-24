# Importando os para utilizar comandos do terminal durante o código.
import os

# Crio uma lista global na qual será referênciada durante o código e receberá valores,
# assim posso fazer essa lista dialogar com outras funcções fora do seu escopo.
global_valores_vendas = []

# Declara uma função apenas para limpar o terminal de textos deixando o código mais bonito.
def limpar_terminal():
    # Comando 'clear' funciona em sistemas Unix/Linux/macOS. 
    # Em Windows, você usaria 'cls'.
    os.system('clear')

# Declaro uma função para printar o memu básico com o nome do usuário no subtítulo.
def menu():
    print("Olá, " + nome_user + "!\nSeja bem vindo ao SellInspector - Analisador de Dados de Vendas!\n")
    print("=" * 50)
    print(" MENU DE OPÇÕES")
    print("—" * 35)
    print(" 1 ------ Inserir vendas")
    print(" 2 ------ Ver análises")
    print(" 0 ------ Encerrar SellInspector")
    print("=" * 50)
    print("\n")

# Aqui começa o que faz o código funcionar de verdade, a função que insere a quantidade de vendas e os valores das vendas,
# armazenando os valores em uma lista.
def inserir_vendas():
    # Lista local para armazenar as vendas inseridas nesta sessão.
    valores_vendas = []
    
    try:
        # Pede a quantidade de vendas e tenta converter para inteiro (int).
        quantidade_vendas = int(input("Nesse módulo, você poderá inserir a quantidade de vendas, caso essa não seja sua primeira vez este módulo, as vendas serão inseridas no final da lista. \nE caso queira limpar a lista, digite CLEAR.\nInsira a quantidade de vendas a serem contabilizadas: \n"))
    
        # Laço 'for' para iterar e solicitar o valor de cada venda.
        for i in range(quantidade_vendas):  
            # Pede o valor da venda e converte para float (número decimal), considerando que haverão vendas com centavos.
            valor = float(input(f"Insira o valor da {i + 1}° venda: "))
            # Adiciona o valor à lista local.
            valores_vendas.append(valor)
            
        # Retorna a lista com as vendas recém-inseridas.
        return valores_vendas
    
    except ValueError:
        # Bloco que captura erros se a entrada não for um número válido ou o usuário queira limpar a lista.
        print("Uma das entradas foi inválida OU você quis limpar a lista. Para o seu benefício, retornarei a lista com as últimas vendas feitas para você.")

		# O método .clear
		valores_vendas.clear()
        
        # Retorna uma lista vazia em caso de erro.
        return valores_vendas
            
# Função responsável por realizar os cálculos estatísticos e exibir as análises.
def ver_analises(valores_vendas):
    print("As análises de suas vendas contém: número total de transações, o valor total de suas vendas, o maior e menor valor e o ticket médio. Essas informações estão logo abaixo, espero que tenha feito boas vendas!\n")
    
    # Verifica se a lista de vendas está vazia.
    if not valores_vendas:
        print("Não há valores para serem analisados. Vendeu nada?")
        return # Encerra a função se não houver dados.
        
    # Cálculos estatísticos básicos usando funções embutidas do Python.
    numero_vendas = len(valores_vendas) # Conta o número de elementos.
    total_venda = sum(valores_vendas) # Soma todos os valores.
    media_venda = total_venda / numero_vendas # Calcula o ticket médio.
    maior_venda = max(valores_vendas) # Encontra o valor máximo.
    menor_venda = min(valores_vendas) # Encontra o valor mínimo.
    
    # Exibição dos dados de entrada.
    print(f"Valores das vendas inseridos por você: {valores_vendas}")
    print(f"Valores das vendas em ordem crescente: {sorted(valores_vendas)}")
    print(f"Valores das vendas em ordem decrescente: {sorted(valores_vendas, reverse=True)}\n")
    
    # Exibição dos resultados principais, formatados como real (R$) pensei em transformar para dólar também, mas fiquei com preguiça kkkkkk.
    print(f"VALOR TOTAL DE VENDAS: R$ {total_venda:,.2f}")
    print(f"NÚMERO TOTAL DE TRANSAÇÕES: {numero_vendas}")
    
    print("—" * 35)
    
    # Exibição dos resultados de média, máximo e mínimo.
    print(f"Média de vendas (Ticket Médio): R$ {media_venda:,.2f}")
    print(f"Maior venda: R$ {maior_venda:,.2f}")
    print(f"Menor venda: R$ {menor_venda:,.2f}")

# Inicialização do programa: limpa o terminal e pede o nome do usuário.
limpar_terminal()

nome_user = input("Antes de continuar, por favor, insira seu nome: ")

limpar_terminal()

# Variável de controle para o loop principal.
alternativa = 67 # Inicia com qualquer valor diferente de 0, sixis seven.

# O loop principal (while) do programa. Mantém o menu rodando até que o usuário escolha '0'.
while alternativa != 0:
    limpar_terminal()
    menu() # Exibe o menu de opções.
    
    try: # Inicia o bloco de tratamento de exceções para a escolha do menu.
        # Pede ao usuário que escolha uma opção e converte para inteiro.
        alternativa = int(input("Escolha uma das opções do menu: "))
    
        if alternativa == 1:
            # Opção 1: Inserir Vendas
            limpar_terminal()
            
            dados_vendas = inserir_vendas() # Coleta as novas vendas.
            
            # Adiciona os novos dados à lista global.
            global_valores_vendas.extend(dados_vendas)
            
            # Feedback e pausa.
            print("Os valores das vendas foram inseridos e armazenados. Recomendo analisarmos eles agora no módulo 2, pressione ENTER para continuar.")
            input()
            
        elif alternativa == 2:
            # Opção 2: Ver Análises
            limpar_terminal()
            
            ver_analises(global_valores_vendas) # Executa a análise.
            
            # Feedback e pausa.
            print("Os dados foram analisados com sucesso. Pressione ENTER para continuar.")
            input()
            
        elif alternativa == 0:
            # Opção 0: Encerrar
            print("\nEncerrando SellInspector. Até a próxima análise, " + nome_user + "!")
            # O loop encerrará automaticamente após esta execução.
            
        else: 
            # Qualquer outra entrada numérica.
            print("\nOpção inválida. Pressione 1, 2 ou 0 para realizar alguma operação. Pressione ENTER para continuar.")
            input()
            
    except ValueError:
        # Se o usuário digitar texto ou algo não inteiro no menu.
        print("\nEntrada inválida. Digite um número inteiro. Pressione ENTER para continuar.")
        input()
