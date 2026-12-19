"""Testes da semana 01. Não edite este arquivo."""
from exercicios_01 import saudacao, soma, media, celsius_para_fahrenheit, metros_para_centimetros

def test_saudacao():
    assert saudacao("Ana") == "Olá, Ana!"
    assert saudacao("Vinicius") == "Olá, Vinicius!"

def test_soma():
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0
    assert soma(2.5, 0.5) == 3.0

def test_media():
    assert media(7, 8, 9) == 8
    assert media(10, 5, 6) == 7.0
    assert media(7, 7, 8) == 7.33

def test_celsius_para_fahrenheit():
    assert celsius_para_fahrenheit(0) == 32
    assert celsius_para_fahrenheit(100) == 212
    assert celsius_para_fahrenheit(-40) == -40

def test_metros_para_centimetros():
    assert metros_para_centimetros(1) == 100
    assert metros_para_centimetros(1.5) == 150
    assert isinstance(metros_para_centimetros(2), int)
