# Semana 02 — Operadores, strings e módulos

## 1. Aula (≈3h)
[Curso em Vídeo – Python 3 Mundo 1](https://www.cursoemvideo.com/curso/python-3-mundo-1/), módulos 4 a 6

Assista digitando junto. Pode usar velocidade 1,5x no que já souber.

## 2. Exercícios (≈5h)
Abra `exercicios_02.py` e complete as funções:

1. `contar_vogais(texto)`: Retorna quantas vogais (a, e, i, o, u, com ou sem acento, maiúsculas ou minúsculas) existem no texto.
2. `inverter(texto)`: Retorna o texto ao contrário. Dica: fatiamento [::-1].
3. `iniciais(nome_completo)`: Retorna as iniciais em maiúsculas separadas por ponto. Ex.: 'joão da silva' -> 'J.D.S.'
4. `e_palindromo(texto)`: Retorna True se o texto é palíndromo, ignorando espaços e maiúsculas. Ex.: 'Ame a ema' -> True
5. `hipotenusa(cateto_a, cateto_b)`: Retorna a hipotenusa arredondada para 2 casas. Use o módulo math.

Exercícios bônus do Curso em Vídeo: 16 a 35.

## 3. Conferir
```bash
pytest semana-02 -v
```
Tudo verde? Faça commit e push. O GitHub Actions roda os testes de novo e mostra ✅ ou ❌ no commit.

## 4. Diário de bordo (≈1h)
Atualize o `PROGRESSO.md`: o que aprendi, onde travei, horas estudadas. Abra um Pull Request da semana para o mentor revisar.
