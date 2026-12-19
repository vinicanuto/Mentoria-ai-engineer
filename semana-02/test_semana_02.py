"""Testes da semana 02. Não edite este arquivo."""
from exercicios_02 import contar_vogais, inverter, iniciais, e_palindromo, hipotenusa

def test_contar_vogais():
    assert contar_vogais("python") == 1
    assert contar_vogais("Inteligência Artificial") == 11
    assert contar_vogais("") == 0

def test_inverter():
    assert inverter("abc") == "cba"
    assert inverter("") == ""

def test_iniciais():
    assert iniciais("joão da silva") == "J.D.S."
    assert iniciais("Ana") == "A."

def test_e_palindromo():
    assert e_palindromo("Ame a ema") is True
    assert e_palindromo("arara") is True
    assert e_palindromo("python") is False

def test_hipotenusa():
    assert hipotenusa(3, 4) == 5
    assert hipotenusa(1, 1) == 1.41
