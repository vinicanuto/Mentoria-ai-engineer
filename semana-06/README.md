# Semana 06 — Funções, erros, arquivos e JSON + Projeto 1 (controle de gastos)

## 1. Aula (≈3h)
[Curso em Vídeo – Python 3 Mundo 3](https://www.cursoemvideo.com/curso/python-3-mundo-3/), aulas de funções, módulos e erros + [Pense em Python, cap. 14 – Arquivos](https://penseallen.github.io/PensePython2e/)

Assista digitando junto. Pode usar velocidade 1,5x no que já souber.

## 2. Exercícios (≈5h)
Abra `exercicios_06.py` e complete as funções:

1. `converter_valor(texto)`: Converte texto em reais para float. Aceita '12,50', '12.50' e ' 7 '. Lança ValueError se não for número ou se for <= 0.
2. `adicionar_gasto(gastos, descricao, valor, categoria)`: Adiciona {'descricao', 'valor', 'categoria'} à lista gastos e retorna a lista. Lança ValueError se valor <= 0 ou descricao vazia.
3. `total_por_categoria(gastos)`: Retorna {categoria: total}, com totais arredondados para 2 casas.
4. `salvar(gastos, caminho)`: Salva a lista de gastos em JSON no caminho informado (use encoding='utf-8').
5. `carregar(caminho)`: Lê o JSON e retorna a lista de gastos. Se o arquivo não existir, retorna [].

Projeto 1: depois que os testes passarem, crie um `main.py` com um menu no terminal (adicionar gasto, listar, total por categoria, sair) usando estas funções. Ele é avaliado pela rubrica.

## 3. Conferir
```bash
pytest semana-06 -v
```
Tudo verde? Faça commit e push. O GitHub Actions roda os testes de novo e mostra ✅ ou ❌ no commit.

## 4. Diário de bordo (≈1h)
Atualize o `PROGRESSO.md`: o que aprendi, onde travei, horas estudadas. Abra um Pull Request da semana para o mentor revisar.
