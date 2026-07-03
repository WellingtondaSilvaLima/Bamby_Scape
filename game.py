import pygame
import sys
from settings import *
from states.factory import StateFactory

class Game:
    """
    Controlador principal do jogo Bamby Scape.
    Gerencia a inicialização do Pygame, o Game Loop e o estado atual via StateFactory.
    """
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Bamby Scape")
        
        # Define o ícone da janela
        try:
            icon_img = pygame.image.load(os.path.join(IMAGES_DIR, 'parado.png')).convert_alpha()
            pygame.display.set_icon(icon_img)
        except Exception:
            pass
            
        self.display = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
        self.clock = pygame.time.Clock()
        self.running = True
        
        # Gerenciamento de estados com Factory
        self.current_state_name = "menu"
        self.current_state = StateFactory.create_state(self.current_state_name, self)
        
        # O estado inicial (menu) inicia sua música
        if hasattr(self.current_state, "start_music"):
            self.current_state.start_music()

    def change_state(self, new_state_name):
        """Usa a Factory para trocar de estado e inicia o novo."""
        if hasattr(self.current_state, "stop_music"):
            self.current_state.stop_music()
            
        self.current_state_name = new_state_name
        self.current_state = StateFactory.create_state(self.current_state_name, self)
        
        # O novo estado inicia sua música, caso possua o método
        if hasattr(self.current_state, "start_music"):
            self.current_state.start_music()

    def events(self):
        """Coleta e distribui os eventos para o estado atual."""
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
                
        self.current_state.handle_events(events)

    def update(self):
        """Atualiza a lógica chamando o update do estado atual."""
        self.current_state.update()

    def draw(self):
        """Limpa, pede pro estado desenhar na base, e escala pra tela final."""
        self.display.fill(BLACK)
        
        self.current_state.draw(self.display)
        
        scaled_display = pygame.transform.scale(self.display, (WINDOW_WIDTH, WINDOW_HEIGHT))
        self.window.blit(scaled_display, (0, 0))
        pygame.display.flip()

    def run(self):
        while self.running:
            self.events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
            
        pygame.quit()
        sys.exit()
