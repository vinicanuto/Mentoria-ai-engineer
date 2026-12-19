"""Testes da semana 03. Não edite este arquivo."""
from exercicios_03 import classificar_imc, e_bissexto, situacao_aluno, maior_de_tres

import ast
import inspect
import textwrap

def test_classificar_imc():
    assert classificar_imc(50, 1.80) == "Abaixo do peso"
    assert classificar_imc(70, 1.75) == "Normal"
    assert classificar_imc(85, 1.75) == "Sobrepeso"
    assert classificar_imc(110, 1.70) == "Obesidade"

def test_e_bissexto():
    assert e_bissexto(2024) is True
    assert e_bissexto(2027) is False
    assert e_bissexto(1900) is False
    assert e_bissexto(2000) is True

def test_situacao_aluno():
    assert situacao_aluno(8, 7) == "Aprovado"
    assert situacao_aluno(5, 6) == "Recuperação"
    assert situacao_aluno(3, 4) == "Reprovado"
    assert situacao_aluno(7, 7) == "Aprovado"

def test_maior_de_tres():
    assert maior_de_tres(1, 2, 3) == 3
    assert maior_de_tres(9, 2, 3) == 9
    assert maior_de_tres(-1, -5, -2) == -1

def test_maior_de_tres_sem_max():
    assert maior_de_tres(4, 8, 6) == 8
    arvore = ast.parse(textwrap.dedent(inspect.getsource(maior_de_tres)))
    chamadas = [n.func.id for n in ast.walk(arvore) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)]
    assert "max" not in chamadas, "resolva sem usar max()"
