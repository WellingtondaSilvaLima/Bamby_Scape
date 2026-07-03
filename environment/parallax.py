import pygame
import os
from settings import *

class ParallaxLayer:
    """Uma camada individual do cenário."""
    def __init__(self, image_path, speed_factor):
        # Tenta carregar a imagem, se não der, cria uma superfície vazia
        try:
            full_path = os.path.join(IMAGES_DIR, image_path)
            self.image = pygame.image.load(full_path).convert_alpha()
            # Escalar a imagem para a altura base (pode ser que a largura fique maior)
            img_w = self.image.get_width()
            img_h = self.image.get_height()
            
            # Queremos que a imagem ocupe a tela toda na vertical. 
            # Se for menor ou maior, a gente escala proporcionalmente.
            scale_ratio = BASE_HEIGHT / img_h
            new_w = int(img_w * scale_ratio)
            self.image = pygame.transform.scale(self.image, (new_w, BASE_HEIGHT))
            
        except FileNotFoundError:
            print(f"Aviso: Não encontrou a imagem do parallax: {image_path}")
            self.image = pygame.Surface((BASE_WIDTH, BASE_HEIGHT), pygame.SRCALPHA)
            
        self.width = self.image.get_width()
        self.speed_factor = speed_factor
        self.x = 0

    def update(self, scroll_speed):
        """Move a camada para a esquerda baseado na velocidade do jogo e no seu fator."""
        self.x -= scroll_speed * self.speed_factor
        
        # Se a imagem saiu completamente da tela pela esquerda, nós a "puxamos" de volta
        if self.x <= -self.width:
            self.x += self.width

    def draw(self, surface):
        """Desenha a imagem na tela e uma cópia logo ao lado para criar o loop infinito."""
        surface.blit(self.image, (self.x, 0))
        surface.blit(self.image, (self.x + self.width, 0))

class ParallaxBackground:
    """Gerenciador do cenário com efeito Parallax (várias camadas movendo em velocidades diferentes)."""
    def __init__(self):
        # Lista de dicionários com os nomes das imagens e suas respectivas velocidades (fator)
        # 0.1 é muito lento (fundo distante), 1.0 é rápido (primeiro plano)
        layer_data = [
            {"img": "sky.png", "speed": 0.1},
            {"img": "level-moon.png", "speed": 0.2},
            {"img": "sand_back.png", "speed": 0.4},
            {"img": "sand.png", "speed": 0.6},
            {"img": "sand&objects1.png", "speed": 0.8},
            {"img": "sand&objects2.png", "speed": 0.9},
            {"img": "sand&objects3.png", "speed": 1.0}
        ]
        
        self.layers = []
        for data in layer_data:
            layer = ParallaxLayer(data["img"], data["speed"])
            self.layers.append(layer)

    def update(self, scroll_speed):
        """Atualiza todas as camadas."""
        for layer in self.layers:
            layer.update(scroll_speed)

    def draw(self, surface):
        """Desenha todas as camadas (de trás pra frente)."""
        for layer in self.layers:
            layer.draw(surface)
