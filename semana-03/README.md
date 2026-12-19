# Semana 03 — Condicionais (if / elif / else)

## 1. Aula (≈3h)
[Curso em Vídeo – Python 3 Mundo 2](https://www.cursoemvideo.com/curso/python-3-mundo-2/), aulas de condições

Assista digitando junto. Pode usar velocidade 1,5x no que já souber.

## 2. Exercícios (≈5h)
Abra `exercicios_03.py` e complete as funções:

1. `classificar_imc(peso, altura)`: Calcula IMC = peso / altura². Retorna 'Abaixo do peso' (< 18.5), 'Normal' (< 25), 'Sobrepeso' (< 30) ou 'Obesidade'.
2. `e_bissexto(ano)`: Retorna True se o ano é bissexto: divisível por 4 e não por 100, ou divisível por 400.
3. `situacao_aluno(nota1, nota2)`: Média >= 7: 'Aprovado'. Média >= 5: 'Recuperação'. Senão: 'Reprovado'.
4. `maior_de_tres(a, b, c)`: Retorna o maior dos três números SEM usar a função max().

Exercícios bônus do Curso em Vídeo: 36 a 45.

## 3. Conferir
```bash
pytest semana-03 -v
```
Tudo verde? Faça commit e push. O GitHub Actions roda os testes de novo e mostra ✅ ou ❌ no commit.

## 4. Diário de bordo (≈1h)
Atualize o `PROGRESSO.md`: o que aprendi, onde travei, horas estudadas. Abra um Pull Request da semana para o mentor revisar.
