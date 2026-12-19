"""Testes da semana 05. Não edite este arquivo."""
from exercicios_05 import contar_palavras, media_turma, total_carrinho, remover_duplicados, maior_e_menor

def test_contar_palavras():
    assert contar_palavras("IA é IA e dados são dados") == {"ia": 2, "é": 1, "e": 1, "dados": 2, "são": 1}
    assert contar_palavras("") == {}

def test_media_turma():
    assert media_turma({"Ana": [8, 9], "Bruno": [5, 6, 7]}) == {"Ana": 8.5, "Bruno": 6.0}

def test_total_carrinho():
    itens = [{"nome": "café", "preco": 12.5, "qtd": 2}, {"nome": "pão", "preco": 0.8, "qtd": 10}]
    assert total_carrinho(itens) == 33.0
    assert total_carrinho([]) == 0

def test_remover_duplicados():
    assert remover_duplicados([3, 1, 3, 2, 1]) == [3, 1, 2]
    original = [1, 1]
    remover_duplicados(original)
    assert original == [1, 1], "não altere a lista original"

def test_maior_e_menor():
    assert maior_e_menor([4, 9, -2, 7]) == (9, -2)
