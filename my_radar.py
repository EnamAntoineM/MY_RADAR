import sys
from arcade.shape_list import ShapeElementList as ShapeList
from arcade import SpriteList, Sprite, load_texture
from arcade import View, Window
from arcade import run as StartSimulation
from src.constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_TITLE,
    BG_IMG_PATH,
)
from src.config_parsing.args_check import args_check
from src.config_parsing.parser import config_parser
from src.setup.setup_planes import setup_planes
from src.setup.setup_towers import setup_towers


class MyRadarView(View):
    def __init__(self, plane_conflines, tower_conflines):
        super().__init__()
        self.plane_conflines = plane_conflines
        self.tower_conflines = tower_conflines

        # Create the SpriteList
        self.sprites = SpriteList()

        # Create the shape lists
        self.shapes = ShapeList()

        # Create the background image texture and sprite
        # We center the image --- no scaling needed since the image has the
        # same size as the simulation window
        self.bg_texture = load_texture(BG_IMG_PATH)
        self.bg_sprite = Sprite(
            self.bg_texture,
            center_x=SCREEN_WIDTH / 2,
            center_y=SCREEN_HEIGHT / 2,
        )

        self.plane_sprite_list, self.hitbox_list, self.plane_class_list = setup_planes(
            plane_conflines
        )

        self.tower_sprite_list, self.safe_zone_list, self.tower_class_list = (
            setup_towers(tower_conflines)
        )

        self.sprites.append(self.bg_sprite)
        self.sprites.extend(self.plane_sprite_list)
        self.sprites.extend(self.tower_sprite_list)

    def on_draw(self):
        # Clear the screen
        self.clear()

        # Draw the shapes and the sprites
        self.sprites.draw()
        self.hitbox_list.draw()
        self.safe_zone_list.draw()


# In python arcade, the origin of the screen is at the bottom left
def main(plane_conflines, tower_conflines) -> None:
    # Create the simulation window
    window = Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=False)

    # Create and setup the simulation view
    my_radar = MyRadarView(
        plane_conflines=plane_conflines, tower_conflines=tower_conflines
    )

    # Draw the game simulation view on the window
    window.show_view(my_radar)

    # Start the simulation loop
    StartSimulation()


if __name__ == "__main__":
    argc = (
        len(sys.argv) - 1
    )  # gets the arguments count from the command line excluding the program's name
    argv = sys.argv[
        1:
    ]  # gets the arguments skipping the first one which is the program's name --- using list slicing
    args_check(argc, argv)
    plane_conflines, tower_conflines = config_parser(argv[0])
    main(plane_conflines, tower_conflines)
