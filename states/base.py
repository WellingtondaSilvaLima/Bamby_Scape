from abc import ABC, abstractmethod

class State(ABC):
    """
    Classe abstrata base para todos os estados do jogo (Menu, Fase, GameOver).
    """
    def __init__(self, game):
        self.game = game

    @abstractmethod
    def handle_events(self, events):
        pass

    @abstractmethod
    def update(self):
        pass

    @abstractmethod
    def draw(self, surface):
        pass
