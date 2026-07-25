# Game Engine & Grid Logic Initialization

class GameEngine:
    def __init__(self, grid_size=8):
        self.grid_size = grid_size
        self.state = "INITIALIZING"
        self.score = 0

    def start_game(self):
        self.state = "RUNNING"
        print(f"Game started on a {self.grid_size}x{self.grid_size} grid.")

    def update_logic(self):
        # Core mechanics loop placeholder
        pass

if __name__ == "__main__":
    game = GameEngine()
    game.start_game()
