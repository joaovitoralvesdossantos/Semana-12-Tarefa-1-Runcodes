# Função para calculo de aumento de população
def paises(a, b):
    paisa = a
    paisb = b
    t = 0
    
    # Se a população 'a' começa maior que 'b'
    if paisa > paisb:
        # loop inicia
        while paisb <= paisa:
            paisa = paisa * 1.02  
            paisb = paisb * 1.03  
            t += 1

        return t
    
    # Se a população 'a' começa menor que 'b'
    elif paisa < paisb:
        # loop inicia
        while paisa <= paisb:
            paisa = paisa * 1.03  
            paisb = paisb * 1.02  
            t += 1

        return t
    
# Função principal
def main():
    
    # entrada de dados
    a = int(input("Digite a população do país A: ").strip())
    b = int(input("Digite a população do país B: ").strip())  

    # processamento
    resultado = paises(a, b)

    # saída de dados
    print(f"Levará {resultado} anos para o país B ultrapassar o A.")

# Chama a função principal
if __name__ == '__main__':
    main()