# Jogo da Velha — Busca Heurística

## Integrantes

- André Estevão
- Carlos Magno
- Erik Kestring
- Gabriel da Silva
- Vytor de Oliveira

---

Jogo da velha para terminal onde o jogador humano enfrenta uma IA baseada em busca heurística. Desenvolvido em Python puro, sem dependências externas.

---

## Como executar

```bash
python jogo_velha_heuristica.py
```

> Em sistemas Linux/Mac, use `python3` no lugar de `python`.

---

## Como jogar

O tabuleiro é numerado de 1 a 9, da esquerda para a direita e de cima para baixo:

```
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
```

Digite o número da posição onde deseja jogar. Você joga com **X**, a IA joga com **O**.

---

## Abordagem — Busca Heurística

A IA não calcula todas as possibilidades do jogo. Em vez disso, avalia cada turno seguindo uma fila de prioridades fixa e executa a primeira regra que se aplicar:

| Prioridade | Ação |
|---|---|
| 1 | **Vencer** — se puder completar três em linha, faz isso |
| 2 | **Bloquear** — se o humano puder vencer na próxima jogada, ocupa essa posição |
| 3 | **Centro** — ocupa a posição central (5), que participa de 4 combinações vencedoras |
| 4 | **Canto** — ocupa qualquer canto livre (1, 3, 7 ou 9) |
| 5 | **Lado** — ocupa qualquer lado livre (2, 4, 6 ou 8) |

Essa lógica garante que a IA nunca perca por descuido e vença sempre que o humano cometer um erro.

---

## Requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa necessária

---

## Estrutura do código

```
jogo_velha_heuristica.py
├── novo_tabuleiro()         cria o tabuleiro vazio
├── exibir_tabuleiro()       renderiza o estado atual no terminal
├── verificar_vencedor()     checa se um jogador completou três em linha
├── empate()                 verifica se todas as posições estão ocupadas
├── posicoes_livres()        retorna os índices das células disponíveis
├── pode_vencer()            detecta jogada vencedora ou de bloqueio
├── jogada_pc()              aplica a heurística e retorna o índice escolhido
├── obter_jogada_humano()    lê e valida a entrada do usuário
└── jogar()                  loop principal da partida
```

---

## Sobre o projeto

Atividade desenvolvida para a disciplina de Inteligência Artificial — Unidade 3.  
Objetivo: implementar um agente jogador de jogo da velha utilizando busca heurística como mecanismo de decisão.