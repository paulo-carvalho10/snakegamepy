import curses
import random
import time

# Inicializa a tela
tela = curses.initscr()
curses.curs_set(0)  # Esconde o cursor
altura_tela, largura_tela = tela.getmaxyx()
janela = curses.newwin(altura_tela, largura_tela, 0, 0)
janela.keypad(1)
janela.timeout(100)  # Atualização a cada 100ms

# Posição inicial da cobrinha
cobra_x = largura_tela // 4
cobra_y = altura_tela // 2
cobra = [
    [cobra_y, cobra_x],
    [cobra_y, cobra_x - 1],
    [cobra_y, cobra_x - 2]
]

# Posição da comida
comida = [altura_tela // 2, largura_tela // 2]
janela.addch(comida[0], comida[1], curses.ACS_PI)

# Direção inicial
tecla = curses.KEY_RIGHT

pontuacao = 0

while True:
    proxima_tecla = janela.getch()
    tecla = tecla if proxima_tecla == -1 else proxima_tecla

    # Calcula nova posição da cabeça
    cabeca = cobra[0][:]
    if tecla == curses.KEY_DOWN:
        cabeca[0] += 1
    elif tecla == curses.KEY_UP:
        cabeca[0] -= 1
    elif tecla == curses.KEY_LEFT:
        cabeca[1] -= 1
    elif tecla == curses.KEY_RIGHT:
        cabeca[1] += 1

    # Condições de fim de jogo
    if (
        cabeca[0] in [0, altura_tela] or
        cabeca[1] in [0, largura_tela] or
        cabeca in cobra
    ):
        curses.endwin()
        print(f"Fim de Jogo! Sua pontuação foi {pontuacao}")
        break

    # Insere nova cabeça
    cobra.insert(0, cabeca)

    # Verifica se comeu a comida
    if cabeca == comida:
        pontuacao += 1
        comida = None
        while comida is None:
            nova_comida = [
                random.randint(1, altura_tela - 2),
                random.randint(1, largura_tela - 2)
            ]
            comida = nova_comida if nova_comida not in cobra else None
        janela.addch(comida[0], comida[1], curses.ACS_PI)
    else:
        rabo = cobra.pop()
        janela.addch(rabo[0], rabo[1], ' ')

    # Desenha a cobrinha
    janela.addch(cobra[0][0], cobra[0][1], curses.ACS_CKBOARD)