import pygame
import os
from settings import *
from states.base import State

class Menu(State):
    """
    Classe responsável por gerenciar e renderizar a tela de Menu Principal.
    """
    def __init__(self, game):
        super().__init__(game)
        self.active = True
        
        # Carregando imagem de fundo e ajustando ao tamanho base (8-bit style)
        bg_path = os.path.join(IMAGES_DIR, 'menu.png')
        try:
            self.background = pygame.image.load(bg_path).convert()
            self.background = pygame.transform.scale(self.background, (BASE_WIDTH, BASE_HEIGHT))
        except FileNotFoundError:
            print(f"Erro: Imagem {bg_path} não encontrada.")
            self.background = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
            self.background.fill(BLACK)
            
        # Opções do menu
        self.options = ["Começar o jogo", "Objetivo do jogo", "Controles", "Sair"]
        self.selected_index = 0
        
        # Fontes
        # Usamos pygame.font.match_font para tentar pegar uma fonte assustadora do sistema (Windows)
        font_path = pygame.font.match_font(FONT_NAME)
        if not font_path:
            font_path = pygame.font.match_font(FALLBACK_FONT)
            
        self.title_font = pygame.font.Font(font_path, 40)
        self.option_font = pygame.font.Font(font_path, 20)
        self.text_font = pygame.font.Font(font_path, 16)
        
        self.current_screen = "main"

    def start_music(self):
        """Inicia a música de fundo em loop."""
        music_path = os.path.join(SOUNDS_DIR, 'menu.wav')
        try:
            pygame.mixer.music.load(music_path)
            # O parâmetro -1 faz a música repetir infinitamente (loop)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print(f"Erro ao carregar música do menu: {e}")

    def stop_music(self):
        """Para a música de fundo."""
        pygame.mixer.music.stop()

    def handle_events(self, events):
        """Lida com os eventos de teclado no menu."""
        for event in events:
            if event.type == pygame.KEYDOWN:
                if self.current_screen == "main":
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN:
                        self.select_option()
                else:
                    if event.key in [pygame.K_RETURN, pygame.K_ESCAPE]:
                        self.current_screen = "main"

    def select_option(self):
        """Executa a ação da opção selecionada no menu."""
        selected = self.options[self.selected_index]
        if selected == "Começar o jogo":
            self.game.change_state("playing")
        elif selected == "Objetivo do jogo":
            self.current_screen = "objective"
        elif selected == "Controles":
            self.current_screen = "controls"
        elif selected == "Sair":
            self.game.running = False

    def update(self):
        """Atualiza a lógica do menu (obrigatório pela ABC State)."""
        pass

    def draw_text(self, text, font, color, surface, x, y, center=True):
        """Método auxiliar para desenhar textos."""
        text_obj = font.render(text, True, color)
        text_rect = text_obj.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        surface.blit(text_obj, text_rect)

    def draw(self, surface):
        """Desenha todos os elementos do menu na tela base."""
        # Desenha o fundo
        surface.blit(self.background, (0, 0))
        
        # Filtro escuro na imagem do menu
        dark_filter = pygame.Surface((BASE_WIDTH, BASE_HEIGHT), pygame.SRCALPHA)
        dark_filter.fill((0, 0, 0, 120)) # Preto com 120 de alpha
        surface.blit(dark_filter, (0, 0))
        
        if self.current_screen == "main":
            # Desenha o Título do Jogo
            self.draw_text("Bamby Scape", self.title_font, DARK_RED, surface, BASE_WIDTH // 2, 40)
            
            # Desenha as Opções
            start_y = 100
            for i, option in enumerate(self.options):
                color = RED if i == self.selected_index else WHITE
                # Adiciona um marcador '> ' na opção selecionada
                text = f"> {option} <" if i == self.selected_index else option
                self.draw_text(text, self.option_font, color, surface, BASE_WIDTH // 2, start_y + (i * 30))
                
        elif self.current_screen == "objective":
            # Retângulo cinza transparente
            bg_rect = pygame.Surface((BASE_WIDTH - 20, BASE_HEIGHT - 40), pygame.SRCALPHA)
            bg_rect.fill((50, 50, 50, 200)) # Cinza escuro transparente
            surface.blit(bg_rect, (10, 20))
            
            self.draw_text("Objetivo", self.title_font, DARK_RED, surface, BASE_WIDTH // 2, 30)
            linhas = [
                "O jogo Bamby Scape é um jogo de terror",
                "feito para dar um pouco de aflição ao",
                "jogar mesmo. Bamby é um cervo que",
                "precisa escapar de todos os obstáculos e",
                "sobreviver ao apocalipse. Você tem três",
                "minutos, não caia e nem se atrase,",
                "pois eles estão vindo atrás de você."
            ]
            for i, linha in enumerate(linhas):
                self.draw_text(linha, self.text_font, WHITE, surface, BASE_WIDTH // 2, 80 + (i * 15))
            self.draw_text("Pressione ENTER para voltar", self.option_font, RED, surface, BASE_WIDTH // 2, BASE_HEIGHT - 30)
            
        elif self.current_screen == "controls":
            # Retângulo cinza transparente
            bg_rect = pygame.Surface((BASE_WIDTH - 40, BASE_HEIGHT - 60), pygame.SRCALPHA)
            bg_rect.fill((50, 50, 50, 200)) # Cinza escuro transparente
            surface.blit(bg_rect, (20, 30))
            
            self.draw_text("Controles", self.title_font, DARK_RED, surface, BASE_WIDTH // 2, 40)
            linhas = [
                "Espaço: Iniciar jogo e Pular",
                "Espaço duas vezes: Pulo Duplo"
            ]
            for i, linha in enumerate(linhas):
                self.draw_text(linha, self.text_font, WHITE, surface, BASE_WIDTH // 2, 100 + (i * 20))
            self.draw_text("Pressione ENTER para voltar", self.option_font, RED, surface, BASE_WIDTH // 2, BASE_HEIGHT - 30)
