total_produtos = 0
soma_precos = 0.0
produtos_acima_100 = 0

produto_mais_caro = ""
maior_preco = 0.0

print("--- CADASTRO DE PRODUTOS ---")
print("(Digite 'sair' no nome do produto para encerrar)\n")

while True:
    # Solicita o nome do produto
    nome = input("Nome do produto: ").strip()
    
    # Condição de parada
    if nome.lower() == 'sair':
        break
    
    # Solicita o preço do produto
    try:
        preco = float(input(f"Preço de '{nome}': R$ "))
    except ValueError:
        print("Preço inválido! Por favor, insira um número. Tente cadastrar o produto novamente.\n")
        continue