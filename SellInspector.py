import os

global_valores_vendas = []

def limpar_terminal():
    os.system('clear')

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
	
def inserir_vendas():
	valores_vendas = []
	
	try:
		quantidade_vendas = int(input("Nesse módulo, você poderá inserir a quantidade de vendas, caso essa não seja sua primeira vez este módulo, as vendas serão inseridas no final da lista. \nE caso queira limpar a lista, digite CLEAR.\nInsira a quantidade de vendas a serem contabilizadas: \n"))
	
		for i in range(quantidade_vendas):  
			valor = float(input(f"Insira o valor da {i + 1}° venda: "))
			valores_vendas.append(valor)
			
		return valores_vendas
	
	except ValueError:
		print("Uma das entradas foi inválida OU você quis limpar a lista. Para o seu benefício, retornarei a lista com as últimas vendas feitas para você.")
		
		valores_vendas.clear()
		
		return valores_vendas
			

def ver_analises(valores_vendas):
	print("As análises de suas vendas contém: número total de transações, o valor total de suas vendas, o maior e menor valor e o ticket médio. Essas informações estão logo abaixo, espero que tenha feito boas vendas!\n")
	
	if not valores_vendas:
		print("Não há valores para serem analisados. Vendeu nada?")
		return
		
	numero_vendas = len(valores_vendas)
	total_venda = sum(valores_vendas)
	media_venda = total_venda / numero_vendas
	maior_venda = max(valores_vendas)
	menor_venda = min(valores_vendas)
	
	print(f"Valores das vendas inseridos por você: {valores_vendas}")
	print(f"Valores das vendas em ordem crescente: {sorted(valores_vendas)}")
	print(f"Valores das vendas em ordem decrescente: {sorted(valores_vendas, reverse=True)}\n")
	print(f"VALOR TOTAL DE VENDAS: R$ {total_venda:,.2f}")
	print(f"NÚMERO TOTAL DE TRANSAÇÕES: {numero_vendas}")
	
	print("—" * 35)
	
	print(f"Média de vendas (Ticket Médio): R$ {media_venda:,.2f}")
	print(f"Maior venda: R$ {maior_venda:,.2f}")
	print(f"Menor venda: R$ {menor_venda:,.2f}")

limpar_terminal()

nome_user = input("Antes de continuar, por favor, insira seu nome: ")

limpar_terminal()

alternativa = 67

while alternativa != 0:
	limpar_terminal()
	menu()
	
	try: 
		alternativa = int(input("Escolha uma das opções do menu: "))
	
		if alternativa == 1:
			limpar_terminal()
			
			dados_vendas = inserir_vendas()
			
			global_valores_vendas.extend(dados_vendas)
			
			print("Os valores das vendas foram inseridos e armazenados. Recomendo analisarmos eles agora no módulo 2, pressione ENTER para continuar.")
			input()
			
		elif alternativa == 2:
			limpar_terminal()
			
			ver_analises(global_valores_vendas)
			
			print("Os dados foram analisados com sucesso. Pressione ENTER para continuar.")
			input()
			
		elif alternativa == 0:
			print("\nEncerrando SellInspector. Até a próxima análise, " + nome_user + "!")
			
		else: 
			print("\nOpção inválida. Pressione 1, 2 ou 0 para realizar alguma operação. Pressione ENTER para continuar.")
			input()
			
	except ValueError:
		print("\nEntrada inválida. Digite um número inteiro. Pressione ENTER para continuar.")
		input()
