from Random_Number import numero_maquina

def main():
    numero_aleatorio = numero_maquina()
    numeros_escolhidos = []
    while True:
        try:
            numero_escolhido = int(input("Selecione um numero de 1 a 100: "))
            if numero_escolhido > 100 or numero_escolhido < 1:
                print("Escolha um número entre 1 e 100, nem maior, nem menor que isso\n")
                continue
            elif numero_escolhido in numeros_escolhidos:
                print("Esse número já foi! Tente outro\n")
            else:
                if numero_escolhido!=numero_aleatorio:
                    numeros_escolhidos.append(numero_escolhido)
                    print("Muito baixo! Tente denovo ;)\n") if numero_escolhido<numero_aleatorio else print("Muito alto!Tente denovo ;)\n")
                    continue
                else:
                    print(f"Parabéns! Você acertou o número {numero_aleatorio}.")
                    break


        except:
            print("Entrada inválida: Informe um numero inteiro de 1 a 100, sem letras ou decimais\n")



if __name__ == "__main__":
    main()