import sys
import arcade
from src.constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE
from src.config_parsing.args_check import args_check


class RadarSimulation(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=False)


def main() -> None:
    window = RadarSimulation()
    arcade.run()


if __name__ == "__main__":
    argc = (
        len(sys.argv) - 1
    )  # gets the arguments count from the command line excluding the program's name
    argv = sys.argv[
        1:
    ]  # gets the arguments skipping the first one which is the program's name --- using list slicing
    args_check(argc, argv)
    main()
