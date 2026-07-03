import pygame
import os
from settings import *
from states.base import State
from environment.parallax import ParallaxBackground
from environment.obstacle_manager import ObstacleManager
from entities.player import Player
from environment.obstacle_manager import ObstacleManager

class PlayingState(State):
    """Estado principal onde o jogo acontece."""
    def __init__(self, game):
        super().__init__(game)
        self.parallax = ParallaxBackground()
        self.obstacle_manager = ObstacleManager()
        
        # Dificuldade progressiva (velocidade)
        self.base_speed = 2.0
        
        # Configurar canais de áudio para tocar sons simultâneos
        # Canal 0: ambientacao, Canal 1: vilão, Canal 3: dano
        self.channel_ambient = pygame.mixer.Channel(0)
        self.channel_villain = pygame.mixer.Channel(1)
        self.channel_damage = pygame.mixer.Channel(3)
        
        # Atributos do jogador e do jogo
        self.health = 1000
        
        # Controle de Jogo Ativo (Aguardando Início)
        self.game_active = False
        self.player = Player(floor_y=210)
        
        # Gerenciamento de Tempo (3 minutos = 180 segundos)
        self.time_limit = 180.0
        self.start_ticks = 0 # Será definido quando o jogo começar
        self.time_remaining = self.time_limit
        
        # Controle de dano e regeneração
        self.last_damage_time = 0
        self.last_regen_tick = 0
        self.invulnerable_until = 0
        
        # Fontes para a UI
        font_path = pygame.font.match_font(FONT_NAME)
        if not font_path:
            font_path = pygame.font.match_font(FALLBACK_FONT)
        self.ui_font = pygame.font.Font(font_path, 20)
        
        self.load_music()

    def load_music(self):
        """Carrega e toca as músicas em loop."""
        amb_path = os.path.join(SOUNDS_DIR, 'ambientacao.wav')
        vil_path = os.path.join(SOUNDS_DIR, 'sensacao_vilao.wav')
        dano_path = os.path.join(SOUNDS_DIR, 'dano.wav')
        
        try:
            sound_amb = pygame.mixer.Sound(amb_path)
            sound_vil = pygame.mixer.Sound(vil_path)
            
            # Carrega som de dano
            self.sound_dano = pygame.mixer.Sound(dano_path) if os.path.exists(dano_path) else None
            
            # Toca os sons ambientes em loop infinito (-1) nos respectivos canais
            self.channel_ambient.play(sound_amb, loops=-1)
            self.channel_villain.play(sound_vil, loops=-1)
            
            # Ajuste de volume caso necessário
            self.channel_ambient.set_volume(0.5)
            self.channel_villain.set_volume(0.8)
        except Exception as e:
            print(f"Erro ao carregar sons da fase: {e}")

    def handle_events(self, events):
        """Lida com os eventos do jogador durante a fase."""
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    # Permite voltar ao menu
                    self.channel_ambient.stop()
                    self.channel_villain.stop()
                    self.game.change_state("menu")
                    
                if not self.game_active:
                    # Inicia o jogo apertando Espaço
                    if event.key == pygame.K_SPACE:
                        self.start_game()
                else:
                    # Controles enquanto joga
                    if event.key == pygame.K_SPACE:
                        self.player.jump()

    def start_game(self):
        """Inicia os cronômetros e a rolagem."""
        self.game_active = True
        self.player.game_active = True
        now = pygame.time.get_ticks()
        self.start_ticks = now
        self.last_damage_time = now
        self.last_regen_tick = now

    def update(self):
        """Atualiza a lógica (movimento do fundo, posição do jogador, inimigos)."""
        now = pygame.time.get_ticks()
        
        # O player sempre atualiza (pra aplicar gravidade se tiver pulado, etc)
        self.player.update()
        
        if self.game_active:
            # 1. Atualiza o cronômetro
            elapsed_seconds = (now - self.start_ticks) / 1000.0
            self.time_remaining = max(0, self.time_limit - elapsed_seconds)
            
            # 2. Dificuldade progressiva quando falta 2:30 (30 segundos passados)
            extra_speed = max(0, elapsed_seconds - 30) * 0.05
            current_speed = self.base_speed + extra_speed
            
            # 3. Atualiza cenário e obstáculos
            self.parallax.update(current_speed)
            self.obstacle_manager.update(current_speed)
            
            # 4. Lógica de Colisão e Dano
            if now > self.invulnerable_until:
                collisions = pygame.sprite.spritecollide(self.player, self.obstacle_manager.obstacles, False)
                if collisions:
                    # Pega o primeiro obstáculo colidido
                    hit_obstacle = collisions[0]
                    self.health -= hit_obstacle.damage
                    
                    if hasattr(self, 'sound_dano') and self.sound_dano:
                        self.channel_damage.play(self.sound_dano)
                        
                    self.last_damage_time = now
                    self.invulnerable_until = now + 1500 # 1.5s de invulnerabilidade
            
            # 5. Lógica de Regeneração de Vida
            if now - self.last_damage_time >= 1000:
                if now - self.last_regen_tick >= 1000:
                    self.health = min(1000, self.health + 10)
                    self.last_regen_tick = now
                    
            # 6. Condição de Derrota e Vitória
            if self.health <= 0:
                self.channel_ambient.stop()
                self.channel_villain.stop()
                self.game.change_state("game_over")
            elif self.time_remaining <= 0:
                self.channel_ambient.stop()
                self.channel_villain.stop()
                self.game.change_state("victory")
        
        # Futuro: Checar condição de vitória (tempo zerado) ou derrota (vida zerada)

    def draw(self, surface):
        """Desenha o cenário e os personagens na tela."""
        self.parallax.draw(surface)
        if self.game_active:
            self.obstacle_manager.draw(surface)
            
        # Desenha o jogador com efeito de piscar se estiver invulnerável
        now = pygame.time.get_ticks()
        if now < self.invulnerable_until:
            # Pisca a cada 200ms
            if (now // 200) % 2 == 0:
                surface.blit(self.player.image, self.player.rect)
        else:
            surface.blit(self.player.image, self.player.rect)
        
        # Interface do Usuário (HUD)
        # Formata o tempo restante (minutos:segundos)
        mins = int(self.time_remaining) // 60
        secs = int(self.time_remaining) % 60
        time_text = f"{mins:02d}:{secs:02d}"
        
        # Renderiza os textos
        health_surface = self.ui_font.render(f"Vida: {self.health}", True, RED)
        time_surface = self.ui_font.render(f"Tempo: {time_text}", True, WHITE)
        
        # Retângulo escuro no topo para dar contraste na UI
        bg_rect = pygame.Surface((BASE_WIDTH, 25), pygame.SRCALPHA)
        bg_rect.fill((0, 0, 0, 150))
        surface.blit(bg_rect, (0, 0))
        
        # Desenha a Vida e o Tempo na tela
        surface.blit(health_surface, (10, 3))
        surface.blit(time_surface, (BASE_WIDTH - time_surface.get_width() - 10, 3))
        
        if not self.game_active:
            # Texto para iniciar o jogo
            start_text = self.ui_font.render("Aperte Espaço para iniciar", True, WHITE)
            text_rect = start_text.get_rect(center=(BASE_WIDTH // 2, BASE_HEIGHT // 2))
            # Fundo pro texto pra facilitar a leitura
            bg_start = pygame.Surface((text_rect.width + 10, text_rect.height + 10), pygame.SRCALPHA)
            bg_start.fill((0, 0, 0, 150))
            surface.blit(bg_start, (text_rect.x - 5, text_rect.y - 5))
            surface.blit(start_text, text_rect)
