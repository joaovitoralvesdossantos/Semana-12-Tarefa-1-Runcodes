# calcula quantos meses levará para ter o dinheiro suficiente para a compra:
def poupanca(c):

    p = 10000
    carro = c
    t = 0

    while p < carro:
        
        p *= 1.007
        carro *= 1.004
        t += 1

    return t

# Função principal
def main():

    # entrada de dados
    c = int(input("Digite o valor do carro: ").strip())
    
    # processamento
    resultado = poupanca(c)
    
    # saída de dados
    print(f"Levará {round(resultado)} meses para ter o dinheiro suficiente.")

# Chama a função principal
if __name__ == '__main__':
    main()