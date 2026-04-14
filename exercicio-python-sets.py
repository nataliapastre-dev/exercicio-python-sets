# Leitura das listas de clientes de cada projeto
linha1 = input().strip()
linha2 = input().strip()

# Converte cada linha em conjunto (tratando listas vazias)
clientes_projeto1 = set(linha1.split()) if linha1 else set()
clientes_projeto2 = set(linha2.split()) if linha2 else set()

# Identificação dos nomes exclusivos (diferença simétrica)
exclusivos = clientes_projeto1.symmetric_difference(clientes_projeto2)

# Impressão em ordem alfabética ou "Nenhum"
if exclusivos:
    print(' '.join(sorted(exclusivos)))
else:
    print("Nenhum")