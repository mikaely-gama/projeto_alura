alunos = int(input("Digite o número de alunos: "))
monitores = int(input("Digite o número de monitores: "))
convidados = int(input("Digite o número de convidados: "))

total_pessoas = alunos + monitores + convidados

if total_pessoas > 100:
    print("Não é possível acomodar todas as pessoas. Total excede os 100 ingressos.")
elif convidados > 20:
    print("O número de convidados excede o limite de 20.")
else:
    print("Tudo certo! As pessoas podem ser acomodadas no evento.")