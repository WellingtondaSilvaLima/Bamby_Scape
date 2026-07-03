import pygame
import os
from settings import *
from states.base import State
from environment.parallax import ParallaxBackground, ParallaxLayer
from entities.player import Player

class VictoryParallaxBackground(ParallaxBackground):
    """Fundo em parallax específico para a tela de Vitória."""
    def __init__(self):
        super().__init__()
        # Limpa as layers do Parallax original
        self.layers = []
        
        # Camadas da tela de vitória
        layer_data = [
            {"img": "vitoria_1.png", "speed": 0.5},
            {"img": "vitoria_2.png", "speed": 1.0},
            {"img": "vitoria_3.png", "speed": 1.5},
            {"img": "vitoria_4.png", "speed": 2.0}
        ]
        
        for data in layer_data:
            layer = ParallaxLayer(data["img"], data["speed"])
            self.layers.append(layer)

class VictoryState(State):
    """Tela comemorativa que exibe a vitória do jogador."""
    def __init__(self, game):
        super().__init__(game)
        
        self.parallax = VictoryParallaxBackground()
        
        # Cria um player para o usuário brincar
        self.player = Player(floor_y=210)
        self.player.game_active = True # O player já nasce "ativo" pra andar e pular
        
        # Áudio
        self.music_path = os.path.join(SOUNDS_DIR, 'vitoria.wav')
        self.music_playing = False
        
        self.start_time = 0
        
        font_path = pygame.font.match_font(FONT_NAME)
        if not font_path:
            font_path = pygame.font.match_font(FALLBACK_FONT)
        self.title_font = pygame.font.Font(font_path, 80)
        
    def handle_events(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    pygame.mixer.music.stop()
                    self.game.change_state("menu")
                elif event.key == pygame.K_SPACE:
                    self.player.jump()

    def update(self):
        if not self.music_playing:
            try:
                pygame.mixer.music.load(self.music_path)
                pygame.mixer.music.play(-1)
            except Exception as e:
                print(f"Erro ao carregar vitoria.wav: {e}")
            self.music_playing = True
            self.start_time = pygame.time.get_ticks()
            
        # O fundo pode mover numa velocidade constante na tela de vitória
        self.parallax.update(2.0)
        self.player.update()
        
        # Timer de 10 segundos para voltar
        now = pygame.time.get_ticks()
        if now - self.start_time > 10000:
            pygame.mixer.music.stop()
            self.game.change_state("menu")

    def draw(self, surface):
        surface.fill(BLACK)
        self.parallax.draw(surface)
        surface.blit(self.player.image, self.player.rect)
        
        # Texto de Vitória no topo
        title = self.title_font.render("VITÓRIA!", True, YELLOW)
        title_rect = title.get_rect(center=(BASE_WIDTH // 2, 80))
        
        # Fundo escuro atrás do texto para dar contraste no parallax
        bg_rect = pygame.Surface((title_rect.width + 20, title_rect.height + 10), pygame.SRCALPHA)
        bg_rect.fill((0, 0, 0, 150))
        surface.blit(bg_rect, (title_rect.x - 10, title_rect.y - 5))
        
        surface.blit(title, title_rect)
