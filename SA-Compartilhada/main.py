linhas_onibus = []

def busca_onibus(id_onibus, lista): #função que cria o ônibus.

    for onibus in lista: #verifica se o ônibus está na lista, se não estiver, cria o mesmo.
        if id_onibus == onibus["Line"]:
            return onibus
    
    novo_onibus = { #cria o ônibus
        "Line": id_onibus,
        "pass": 0,
    }

    lista.append(novo_onibus) #insere o novo ônibus na lista.
    return novo_onibus

with open('out.csv', 'r') as arquivo: #importa o arquivo .CSV e abre como leitura.

    for linha in arquivo.readlines(): #lê linha por linha do arquivo e separa os dados por virgula.
        dados = linha.strip().split(',')
        
        id_da_linha = int(dados[0]) #recebe os dados transformados em numeros inteiros
        
        onibus_atual = busca_onibus(id_da_linha, linhas_onibus) #variável recebe a função.
        
        for ponto in dados[1:]: #verifica somente os números antes de dois pontos.
            partes = ponto.split(':')

            if len(partes) == 2: #soma todos os passageiros nos ônibus e o armazena.
                entrada = int(partes[0])
                onibus_atual["pass"] += entrada

for onibus in linhas_onibus: #printa todos os ônibus e passageiros.
    print(f"Linha {onibus['Line']}: {onibus['pass']} passageiros")

if linhas_onibus: #verifica e printa o ônibus que atendeu mais e menos passageiros.
    maior = max(linhas_onibus, key=lambda x: x["pass"])
    menor = min(linhas_onibus, key=lambda x: x["pass"])

    print(f"\nLinha com mais passageiros: Linha {maior['Line']} ({maior['pass']} passageiros)")
    print(f"Linha com menos passageiros: Linha {menor['Line']} ({menor['pass']} passageiros)")
else:
    print("Nenhuma linha encontrada.")