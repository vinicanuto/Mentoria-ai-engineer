"""Testes da semana 06. Não edite este arquivo."""
from exercicios_06 import converter_valor, adicionar_gasto, total_por_categoria, salvar, carregar

import pytest

def test_converter_valor():
    assert converter_valor("12,50") == 12.5
    assert converter_valor("12.50") == 12.5
    assert converter_valor(" 7 ") == 7.0

@pytest.mark.parametrize("ruim", ["abc", "", "-3", "0"])
def test_converter_valor_invalido(ruim):
    with pytest.raises(ValueError):
        converter_valor(ruim)

def test_adicionar_gasto():
    gastos = []
    adicionar_gasto(gastos, "Almoço", 25.0, "alimentação")
    assert gastos == [{"descricao": "Almoço", "valor": 25.0, "categoria": "alimentação"}]

def test_adicionar_gasto_invalido():
    with pytest.raises(ValueError):
        adicionar_gasto([], "Almoço", -1, "alimentação")
    with pytest.raises(ValueError):
        adicionar_gasto([], "   ", 10, "alimentação")

def test_total_por_categoria():
    gastos = [
        {"descricao": "Almoço", "valor": 25.0, "categoria": "alimentação"},
        {"descricao": "Ônibus", "valor": 4.4, "categoria": "transporte"},
        {"descricao": "Lanche", "valor": 10.1, "categoria": "alimentação"},
    ]
    assert total_por_categoria(gastos) == {"alimentação": 35.1, "transporte": 4.4}

def test_salvar_e_carregar(tmp_path):
    caminho = tmp_path / "gastos.json"
    gastos = [{"descricao": "Café", "valor": 6.5, "categoria": "alimentação"}]
    salvar(gastos, caminho)
    assert carregar(caminho) == gastos

def test_carregar_arquivo_inexistente(tmp_path):
    assert carregar(tmp_path / "nao_existe.json") == []
