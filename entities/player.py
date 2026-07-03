import pygame
import os
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, floor_y=210):
        super().__init__()
        self.floor_y = floor_y
        
        # Carregando as imagens
        try:
            self.img_parado = pygame.image.load(os.path.join(IMAGES_DIR, 'parado.png')).convert_alpha()
            self.img_andando = pygame.image.load(os.path.join(IMAGES_DIR, 'andando.png')).convert_alpha()
            self.img_pulando = pygame.image.load(os.path.join(IMAGES_DIR, 'pulando.png')).convert_alpha()
        except FileNotFoundError:
            print("Aviso: Imagens do player não encontradas.")
            self.img_parado = pygame.Surface((30, 40)); self.img_parado.fill(WHITE)
            self.img_andando = pygame.Surface((30, 40)); self.img_andando.fill(WHITE)
            self.img_pulando = pygame.Surface((30, 40)); self.img_pulando.fill(WHITE)
            
        # Imagem quando caindo (pulando inclinado pra baixo/direita)
        self.img_caindo = pygame.transform.rotate(self.img_pulando, -15)

        self.image = self.img_parado
        self.rect = self.image.get_rect()
        self.rect.left = 50
        self.rect.bottom = self.floor_y
        
        # Física
        self.y_vel = 0
        self.gravity = 0.5
        self.jump_power = -10.5
        self.double_jump_power = -9.0
        
        # Base X Position
        self.base_x = 50
        
        # Estados
        self.is_jumping = False
        self.can_double_jump = False
        self.game_active = False # Usado para saber se mostramos ele parado ou andando no chão

    def jump(self):
        """Executa o pulo se estiver no chão ou o pulo duplo se estiver no ar."""
        if not self.is_jumping:
            self.is_jumping = True
            self.can_double_jump = True
            self.y_vel = self.jump_power
        elif self.can_double_jump:
            self.can_double_jump = False
            self.y_vel = self.double_jump_power

    def update(self):
        """Aplica gravidade, movimento e altera a animação."""
        if self.game_active:
            # Aplica a gravidade se o jogo começou
            self.y_vel += self.gravity
            self.rect.y += self.y_vel
            
            # Movimento Horizontal (Avança p/ direita no ar, volta quando no chão)
            if self.is_jumping:
                # Se não ultrapassou muito a tela, avança
                if self.rect.x < self.base_x + 100:
                    self.rect.x += 2
            else:
                # Desliza suavemente de volta para a posição original
                if self.rect.x > self.base_x:
                    self.rect.x -= 2

        # Checa colisão com o chão
        if self.rect.bottom >= self.floor_y:
            self.rect.bottom = self.floor_y
            self.y_vel = 0
            self.is_jumping = False
            self.can_double_jump = False

        # Escolhe a imagem correta baseada no estado
        if not self.game_active:
            self.image = self.img_parado
        else:
            if self.is_jumping:
                # Se y_vel < 0 ele está subindo, se y_vel > 0 ele está caindo
                if self.y_vel < 0:
                    self.image = self.img_pulando
                else:
                    self.image = self.img_caindo
            else:
                self.image = self.img_andando
