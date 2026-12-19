# Semana 05 — Listas, tuplas e dicionários

## 1. Aula (≈3h)
[Curso em Vídeo – Python 3 Mundo 3](https://www.cursoemvideo.com/curso/python-3-mundo-3/), aulas de tuplas, listas e dicionários

Assista digitando junto. Pode usar velocidade 1,5x no que já souber.

## 2. Exercícios (≈5h)
Abra `exercicios_05.py` e complete as funções:

1. `contar_palavras(texto)`: Retorna um dicionário {palavra: quantidade}, com as palavras em minúsculas.
2. `media_turma(notas)`: Recebe {'Ana': [8, 9], ...} e retorna {'Ana': 8.5, ...}, médias com 2 casas.
3. `total_carrinho(itens)`: Recebe lista de dicts {'nome', 'preco', 'qtd'} e retorna o total, arredondado para 2 casas.
4. `remover_duplicados(lista)`: Retorna nova lista sem repetidos, mantendo a ordem da primeira aparição.
5. `maior_e_menor(numeros)`: Retorna uma tupla (maior, menor) da lista.

Exercícios bônus do Curso em Vídeo: 72 a 95.

## 3. Conferir
```bash
pytest semana-05 -v
```
Tudo verde? Faça commit e push. O GitHub Actions roda os testes de novo e mostra ✅ ou ❌ no commit.

## 4. Diário de bordo (≈1h)
Atualize o `PROGRESSO.md`: o que aprendi, onde travei, horas estudadas. Abra um Pull Request da semana para o mentor revisar.
