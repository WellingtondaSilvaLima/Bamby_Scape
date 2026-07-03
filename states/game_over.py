import pygame
from settings import *
from states.base import State

class GameOverState(State):
    """Tela exibida quando o jogador perde toda a vida."""
    def __init__(self, game):
        super().__init__(game)
        
        # Tenta carregar a fonte, senão usa a padrão
        font_path = pygame.font.match_font(FONT_NAME)
        if not font_path:
            font_path = pygame.font.match_font(FALLBACK_FONT)
            
        self.title_font = pygame.font.Font(font_path, 80)
        self.msg_font = pygame.font.Font(font_path, 30)
        
        # Áudio
        self.music_path = os.path.join(SOUNDS_DIR, 'derrota.wav')
        
        # Jumpscare (Inimigo)
        img_path = os.path.join(IMAGES_DIR, 'inimigo.png')
        try:
            self.enemy_img = pygame.image.load(img_path).convert_alpha()
        except FileNotFoundError:
            self.enemy_img = pygame.Surface((50, 50))
            self.enemy_img.fill(RED)
            
        self.scale_factor = 1.0
        self.max_scale = max(BASE_WIDTH / self.enemy_img.get_width(), BASE_HEIGHT / self.enemy_img.get_height()) * 1.5
        
        self.start_time = 0
        self.music_playing = False
        
    def handle_events(self, events):
        # Permite pular direto apertando Enter
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    pygame.mixer.music.stop()
                    self.game.change_state("menu")

    def update(self):
        if not self.music_playing:
            try:
                pygame.mixer.music.load(self.music_path)
                pygame.mixer.music.play(-1)
            except Exception as e:
                print(f"Erro ao carregar derrota.wav: {e}")
            self.music_playing = True
            self.start_time = pygame.time.get_ticks()
            
        # Cresce a imagem
        if self.scale_factor < self.max_scale:
            self.scale_factor += 0.05
            
        # Voltar após 5 segundos
        now = pygame.time.get_ticks()
        if now - self.start_time > 5000:
            pygame.mixer.music.stop()
            self.game.change_state("menu")

    def draw(self, surface):
        surface.fill(BLACK)
        
        # Desenha a imagem do inimigo escalada
        if self.scale_factor > 1.0:
            w = int(self.enemy_img.get_width() * self.scale_factor)
            h = int(self.enemy_img.get_height() * self.scale_factor)
            scaled_img = pygame.transform.scale(self.enemy_img, (w, h))
            img_rect = scaled_img.get_rect(center=(BASE_WIDTH // 2, BASE_HEIGHT // 2))
            surface.blit(scaled_img, img_rect)
        else:
            img_rect = self.enemy_img.get_rect(center=(BASE_WIDTH // 2, BASE_HEIGHT // 2))
            surface.blit(self.enemy_img, img_rect)
        
        # Renderiza o texto
        title = self.title_font.render("GAME OVER", True, RED)
        msg = self.msg_font.render("Aperte ENTER para voltar ao Menu", True, WHITE)
        
        # Posiciona na tela
        title_rect = title.get_rect(center=(BASE_WIDTH // 2, BASE_HEIGHT // 2 - 50))
        msg_rect = msg.get_rect(center=(BASE_WIDTH // 2, BASE_HEIGHT // 2 + 50))
        
        surface.blit(title, title_rect)
        surface.blit(msg, msg_rect)
