import pygame
import os
from settings import *

class Obstacle(pygame.sprite.Sprite):
    """Representa um obstáculo animado."""
    
    # Mapeamento do tipo de obstáculo para o dano que ele causa
    DAMAGE_MAP = {
        1: 100,
        2: 150,
        3: 200,
        4: 300,
        5: 400,
        6: 500
    }

    def __init__(self, type_id, sub_id, x_pos, floor_y=210):
        super().__init__()
        self.type_id = type_id
        self.sub_id = sub_id
        self.damage = self.DAMAGE_MAP.get(type_id, 100)
        
        # Carrega a imagem estática específica deste obstáculo
        img_name = f"obstaculo_{type_id}_{sub_id}.png"
        img_path = os.path.join(IMAGES_DIR, img_name)
        try:
            self.image = pygame.image.load(img_path).convert_alpha()
        except FileNotFoundError:
            print(f"Aviso: Não encontrou frame de obstáculo {img_name}")
            self.image = pygame.Surface((30, 30))
            self.image.fill(RED)
                
        self.rect = self.image.get_rect()
        
        # Posiciona o obstáculo
        self.rect.left = x_pos
        self.rect.bottom = floor_y

    def update(self, scroll_speed):
        """Movimenta o obstáculo."""
        # Move para a esquerda na velocidade do cenário
        self.rect.x -= scroll_speed
        
        # Se saiu totalmente da tela, removemos dos grupos do pygame
        if self.rect.right < 0:
            self.kill()
