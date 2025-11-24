# Faz a conta do numero de população de cada ano, de acordo com mortes e nascimentos
def anos(populacao):
    #define o ano inicial
    ano_inicial = 1599
    #define a população inicial que é que o usuario digita:
    populacao_inicial = populacao

    #loop roda enquanto a população estiver acima ou igual a 10% 
    while populacao >= populacao_inicial * 0.10:
        # atualiza o valor de nascimentos
        nascimentos = populacao * 0.01
        # atualiza o valor de mortes
        mortes = populacao * 0.06
        # atualiza o valor final da populacao
        populacao = populacao + nascimentos - mortes
        # atualiza a contagem dos anos
        ano_inicial += 1
        
        # Saída de dados para o usuário
        print(f"{int(ano_inicial)},{int(round(nascimentos))},{int(round(mortes))},{int(round(populacao))}")
        

#função principal
def main():
    #entrada de dados:
    populacao = int(input("Digite a população inicial: ").strip())

    #processamento e saída de dados:
    anos(populacao)

# chama a função principal
if __name__ == '__main__':
    main()