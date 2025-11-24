# calculo de quanto tempo a lebre alcançara a tartaruga:
def corrida(L):
    t = L / 9
    return t

# Função principal
def main():

    # entrada de dados
    L = int(input("Quantos metros a tartaruga sai à frente? ").strip())
    
    # processamento
    resultado = corrida(L)
    
    # saída de dados
    print(f"A lebre alcançará a tartaruga em {round(resultado)} minutos.")

# Chama a função principal
if __name__ == '__main__':
    main()