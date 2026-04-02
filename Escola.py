import numpy as np
import pandas as pd

turma = {
    "Nome": ["João", "Maria", "Pedro", "Ana", "Maciel", "Fernanda", "Carlos", "Beatriz", "Lucas", "Sofia"],
    "idade": [15, 16, 15, 17, 19, 19, 17, 16, 15, 17],
    "nota": [4.5, 9.0, 7.5, 6.0, 5, 8.0, 7.0, 9.2, 8.8, 6.5],
    "status": ["Reprovado", "Aprovado", "Aprovado", "Reprovado", "Reprovado", "Aprovado", "Aprovado", "Aprovado", "Aprovado", "Reprovado"]
}

notas_array = np.array(turma["nota"])
print(f"Média da turma: {notas_array.mean()}")
print(f"Maior nota: {notas_array.max()}")
filtro_np = notas_array[notas_array >= 7.0]
print(f"Notas de alunos aprovados: {filtro_np}")

def verificar_aprovacao(nota):
    if nota >= 7.0:
        return "Aprovado"
    else:
        return "Reprovado"

def coletar_dados():
    input_nome = input("Digite o nome do aluno: ")
    input_idade = int(input("Digite a idade do aluno: "))
    input_nota = float(input("Digite a nota do aluno: "))
    return input_nome, input_idade, input_nota

def controle_cadastro(input_nome, input_idade, input_nota):
    if input_nome == "":
        print("O nome do aluno é obrigatório.")
    else:
        salvar_cadastro(input_nome, input_idade, input_nota)
        exibir_resultado(input_nome, input_nota)

def salvar_cadastro(input_nome,input_idade,input_nota):
    turma["Nome"].append(input_nome)
    turma["idade"].append(input_idade)
    turma["nota"].append(input_nota)
    turma["status"].append(verificar_aprovacao(input_nota))

def exibir_resultado(msg, input_nota):
    if input_nota >= 7.0:
        print(f"{msg} - Aprovado")
    else:
        print(f"{msg} - Reprovado")

df = pd.DataFrame(turma)
filtro = df[(df["nota"] > 6.0) & (df["idade"] > 18)]

input_nome, input_idade, input_nota = coletar_dados()
controle_cadastro(input_nome, input_idade, input_nota)