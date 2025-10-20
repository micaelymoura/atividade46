# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.

lista_notas = []
while True:
    nota = int(input("Digite sua nota: "))
    lista_notas.append(nota)
    resposta = input("Você deseja inserir mais alguma nota? (sim/não): ")
    if resposta == "sim" or resposta == "s":
        print("Continuando...")
        lista_notas.append(nota)
    elif resposta == "não" or resposta == "nao" or resposta == "n":
        print("calculando média agora. ")
        break
    else:
        print("Digite uma resposta que seja sim ou nao.")
quant_notas = len(lista_notas)
soma = sum(lista_notas)
media = (soma / quant_notas)
print(f"Foram informadas {quant_notas} notas.")
print(f"A média das suas notas é: {media}.")


