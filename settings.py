import os

# --- Configurações de Tela (Estilo 8-bit) ---
# Resolução base (tamanho real interno do jogo, padrão NES é 256x240)
BASE_WIDTH = 320
BASE_HEIGHT = 240
# Escala para exibição na tela do PC
SCALE = 2
# Tamanho final da janela
WINDOW_WIDTH = BASE_WIDTH * SCALE
WINDOW_HEIGHT = BASE_HEIGHT * SCALE

FPS = 60

# --- Cores ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
DARK_RED = (139, 0, 0)
GRAY = (100, 100, 100)
YELLOW = (255, 255, 0)

# --- Caminhos (Utilizando caminhos relativos conforme os requisitos) ---
import sys

# O os.path.dirname e __file__ ajudam a garantir que o caminho relativo sempre 
# parta da pasta onde o código fonte está. Mas caso seja compilado via PyInstaller,
# precisamos pegar a pasta do executável, pois os assets não estarão dentro dele.
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
IMAGES_DIR = os.path.join(ASSETS_DIR, 'images')
SOUNDS_DIR = os.path.join(ASSETS_DIR, 'sounds')

# A fonte de terror pode ser definida pegando uma fonte do sistema que parece assustadora
# ou usando a fonte padrão do pygame em vermelho escuro.
# 'chiller' é uma fonte comum do Windows que tem cara de terror.
FONT_NAME = 'chiller' 
FALLBACK_FONT = 'arial'
