total_alunos = int(input("Quantos alunos existem na turma? "))

soma = 0
aprovados = 0
recuperacao = 0
reprovados = 0

for i in range(1, total_alunos + 1):
    nota = float(input(f"Digite a nota do aluno {i}: "))
    soma += nota

    if nota >= 7:
        aprovados += 1
    elif nota >= 5:
        recuperacao += 1
    else:
        reprovados += 1

media = soma / total_alunos

print("\nResultado da turma:")
print(f"Média da turma: {media:.2f}")
print(f"Aprovados: {aprovados}")
print(f"Recuperação: {recuperacao}")
print(f"Reprovados: {reprovados}")