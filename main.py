import arcade
from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE


class RadarSimulation(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=False)


def main() -> None:
    window = RadarSimulation()
    arcade.run()


if __name__ == "__main__":
    main()
