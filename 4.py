# transforma uma data fazendo a soma de cada digito em um número final.
def soma(data):
    # converte a entrada data para string
    data_str = str(data)
    # inicia o contador

    contador = 0
    #loop
    for ch in data_str:
        #transforma o digito em inteiro
        ch = int(ch)
        #pega o digito em inteiro e soma
        contador += ch
        #faz o retorno da soma
    return contador

# Função principal
def main():

    #entrada de dados
    data = input("Digite a data (somente números, ex: 25122023): ").strip()
    
    #processamento
    resultado = soma(data)
    
    #saida de dados
    print(f"A soma dos dígitos é: {resultado}")

# Chama a função principal
if __name__ == '__main__':
    main()