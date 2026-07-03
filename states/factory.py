from states.menu import Menu
from states.playing import PlayingState
from states.game_over import GameOverState
from states.victory import VictoryState

class StateFactory:
    """Factory Pattern: Instancia o estado correto baseado numa string."""
    
    @staticmethod
    def create_state(state_name, game):
        if state_name == "menu":
            return Menu(game)
        elif state_name == "playing":
            return PlayingState(game)
        elif state_name == "game_over":
            return GameOverState(game)
        elif state_name == "victory":
            return VictoryState(game)
        else:
            raise ValueError(f"Estado desconhecido: {state_name}")
