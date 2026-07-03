import pygame
import random
from settings import *
from environment.obstacle import Obstacle

class ObstacleManager:
    """Gerencia a criação (spawn) contínua de obstáculos na tela."""
    def __init__(self):
        # Usamos um Group para facilitar atualização e desenho de todos os obstáculos de uma vez
        self.obstacles = pygame.sprite.Group()
        
        self.last_spawn_time = pygame.time.get_ticks()
        self.last_spawned_type = 0
        
        # Tempo mínimo e máximo entre o surgimento de um obstáculo e outro (em ms)
        self.min_spawn_delay = 3000
        self.max_spawn_delay = 6000
        self.current_delay = random.randint(self.min_spawn_delay, self.max_spawn_delay)

    def update(self, scroll_speed):
        """Spawna novos obstáculos e atualiza os existentes."""
        now = pygame.time.get_ticks()
        
        # Opcional: conforme a velocidade (scroll_speed) aumenta, podemos reduzir os delays
        # Para evitar spawn impossível, fixamos um piso (ex: mínimo de 1500ms)
        speed_multiplier = max(1.0, scroll_speed / 2.0)
        current_min = max(1500, int(self.min_spawn_delay / speed_multiplier))
        current_max = max(2500, int(self.max_spawn_delay / speed_multiplier))
        
        if now - self.last_spawn_time > self.current_delay:
            self.last_spawn_time = now
            self.current_delay = random.randint(current_min, current_max)
            self.spawn_obstacle()
            
        # Atualiza a posição e animação de todos os obstáculos ativos
        self.obstacles.update(scroll_speed)

    def spawn_obstacle(self):
        """Cria um obstáculo aleatório e adiciona ao grupo."""
        while True:
            type_id = random.randint(1, 6)
            # Evita sequência de obstáculos do tipo 5 e 6
            if type_id in [5, 6] and self.last_spawned_type in [5, 6]:
                continue
            break
            
        self.last_spawned_type = type_id
        sub_id = random.randint(1, 3)
        
        # O obstáculo nasce um pouco para fora da tela (à direita)
        spawn_x = BASE_WIDTH + 50
        
        new_obs = Obstacle(type_id, sub_id, spawn_x)
        self.obstacles.add(new_obs)

    def draw(self, surface):
        """Desenha todos os obstáculos do grupo."""
        self.obstacles.draw(surface)
