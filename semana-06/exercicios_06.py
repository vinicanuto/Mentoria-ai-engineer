"""Semana 06 — Funções, erros, arquivos e JSON + Projeto 1 (controle de gastos)

Complete cada função. Rode `pytest semana-06` para conferir.
"""
import json
import os


def converter_valor(texto):
    """Converte texto em reais para float. Aceita '12,50', '12.50' e ' 7 '. Lança ValueError se não for número ou se for <= 0."""
    # TODO: escreva seu código aqui
    raise NotImplementedError


def adicionar_gasto(gastos, descricao, valor, categoria):
    """Adiciona {'descricao', 'valor', 'categoria'} à lista gastos e retorna a lista. Lança ValueError se valor <= 0 ou descricao vazia."""
    # TODO: escreva seu código aqui
    raise NotImplementedError


def total_por_categoria(gastos):
    """Retorna {categoria: total}, com totais arredondados para 2 casas."""
    # TODO: escreva seu código aqui
    raise NotImplementedError


def salvar(gastos, caminho):
    """Salva a lista de gastos em JSON no caminho informado (use encoding='utf-8')."""
    # TODO: escreva seu código aqui
    raise NotImplementedError


def carregar(caminho):
    """Lê o JSON e retorna a lista de gastos. Se o arquivo não existir, retorna []."""
    # TODO: escreva seu código aqui
    raise NotImplementedError
