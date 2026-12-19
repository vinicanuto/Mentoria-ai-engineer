"""Testes da semana 04. Não edite este arquivo."""
from exercicios_04 import tabuada, e_primo, fibonacci, soma_pares, fatorial

def test_tabuada():
    t = tabuada(7)
    assert len(t) == 10
    assert t[0] == "7 x 1 = 7"
    assert t[-1] == "7 x 10 = 70"

def test_e_primo():
    assert [n for n in range(20) if e_primo(n)] == [2, 3, 5, 7, 11, 13, 17, 19]
    assert e_primo(97) is True

def test_fibonacci():
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]

def test_soma_pares():
    assert soma_pares(10) == 30
    assert soma_pares(1) == 0

def test_fatorial():
    assert fatorial(0) == 1
    assert fatorial(5) == 120
    assert fatorial(10) == 3628800
