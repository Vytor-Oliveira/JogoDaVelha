"""
Jogo da Velha — Opção 1: Busca Heurística
==========================================
Heurística utilizada (ordem de prioridade):
  1. Vencer: se o computador pode completar uma linha/coluna/diagonal, faz isso.
  2. Bloquear: se o humano pode vencer na próxima jogada, bloqueia.
  3. Centro: ocupa o centro (posição 5) se estiver livre.
  4. Canto: ocupa qualquer canto livre (posições 1, 3, 7, 9).
  5. Lado: ocupa qualquer lado livre (posições 2, 4, 6, 8).
"""

import os

# ── Constantes ──────────────────────────────────────────────────────────────
HUMANO = "X"
PC     = "O"
VAZIO  = " "

LINHAS_VENCEDORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # linhas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # colunas
    (0, 4, 8), (2, 4, 6),               # diagonais
]

# ── Tabuleiro ────────────────────────────────────────────────────────────────
def novo_tabuleiro():
    return [VAZIO] * 9

def exibir_tabuleiro(tab):
    os.system("cls" if os.name == "nt" else "clear")
    print()
    print("  Posições          Tabuleiro")
    print()
    for linha in range(3):
        i = linha * 3
        nums = f"  {i+1} | {i+2} | {i+3}"
        jogo = f"  {tab[i]} | {tab[i+1]} | {tab[i+2]}"
        print(f"{nums}        {jogo}")
        if linha < 2:
            print("  ---------        ---------")
    print()

# ── Lógica do jogo ───────────────────────────────────────────────────────────
def verificar_vencedor(tab, jogador):
    return any(
        tab[a] == tab[b] == tab[c] == jogador
        for a, b, c in LINHAS_VENCEDORAS
    )

def empate(tab):
    return VAZIO not in tab

def posicoes_livres(tab):
    return [i for i, v in enumerate(tab) if v == VAZIO]

# ── Heurística do computador ─────────────────────────────────────────────────
def pode_vencer(tab, jogador):
    """Retorna o índice da jogada vencedora para 'jogador', ou None."""
    for a, b, c in LINHAS_VENCEDORAS:
        combo = [tab[a], tab[b], tab[c]]
        if combo.count(jogador) == 2 and combo.count(VAZIO) == 1:
            return [a, b, c][combo.index(VAZIO)]
    return None

def jogada_pc(tab):
    """
    Decide a jogada do computador usando heurística:
    1. Vencer imediatamente.
    2. Bloquear vitória do humano.
    3. Centro.
    4. Canto.
    5. Lado.
    """
    # 1. Tentar vencer
    mov = pode_vencer(tab, PC)
    if mov is not None:
        return mov

    # 2. Bloquear
    mov = pode_vencer(tab, HUMANO)
    if mov is not None:
        return mov

    # 3. Centro
    if tab[4] == VAZIO:
        return 4

    # 4. Cantos (índices 0, 2, 6, 8)
    for canto in [0, 2, 6, 8]:
        if tab[canto] == VAZIO:
            return canto

    # 5. Lados (índices 1, 3, 5, 7)
    for lado in [1, 3, 5, 7]:
        if tab[lado] == VAZIO:
            return lado

# ── Entrada do humano ────────────────────────────────────────────────────────
def obter_jogada_humano(tab):
    livres = posicoes_livres(tab)
    while True:
        try:
            entrada = int(input(f"  Sua jogada ({HUMANO}) — escolha 1-9: "))
            idx = entrada - 1
            if idx in livres:
                return idx
            print(f"  Posição inválida ou já ocupada. Livres: {[p+1 for p in livres]}")
        except ValueError:
            print("  Digite um número entre 1 e 9.")

# ── Loop principal ───────────────────────────────────────────────────────────
def jogar():
    print("\n" + "="*40)
    print("   JOGO DA VELHA — Heurística")
    print("="*40)
    print("  Você é X. O computador é O.")

    while True:
        tab = novo_tabuleiro()
        turno = HUMANO  # humano começa

        while True:
            exibir_tabuleiro(tab)

            if turno == HUMANO:
                idx = obter_jogada_humano(tab)
                tab[idx] = HUMANO
                if verificar_vencedor(tab, HUMANO):
                    exibir_tabuleiro(tab)
                    print("  🎉 Parabéns! Você venceu!\n")
                    break
            else:
                print("  Computador está pensando…")
                idx = jogada_pc(tab)
                tab[idx] = PC
                if verificar_vencedor(tab, PC):
                    exibir_tabuleiro(tab)
                    print("  💻 O computador venceu!\n")
                    break

            if empate(tab):
                exibir_tabuleiro(tab)
                print("  🤝 Empate!\n")
                break

            turno = PC if turno == HUMANO else HUMANO

        novamente = input("  Jogar novamente? (s/n): ").strip().lower()
        if novamente != "s":
            print("\n  Até logo!\n")
            break

if __name__ == "__main__":
    jogar()
