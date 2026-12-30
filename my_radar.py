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
from arcade import close_window as EndSimulation
from numpy import array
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
            plane_conflines, tower_conflines
        )

        self.tower_sprite_list, self.safe_zone_list, self.tower_class_list = (
            setup_towers(tower_conflines)
        )

        self.towers_coordinates = array([tower[:2] for tower in self.tower_conflines])
        self.towers_radius = array([tower[2] for tower in self.tower_conflines])

        self.simulation_done = []

        self.sprites.append(self.bg_sprite)
        self.sprites.extend(self.plane_sprite_list)
        self.sprites.extend(self.tower_sprite_list)

    def on_update(self, delta_time):
        # Here we are doing to put all the game logic --- this function automatically runs before the on_draw function that refreshes the canvas
        # We first clear the shapelist of hitbox since they have to be created every frame to update
        self.hitbox_list.clear()
        for plane in self.plane_class_list:
            plane_has_landed = plane.has_landed()
            if plane.is_flying(delta_time):
                if plane_has_landed:
                    print("my_radar: Plane has landed!")
                    self.plane_class_list.remove(plane)
                    self.sprites.remove(plane.sprite)
                    # We are keeping track of the planes that have landed
                    # That way when the number of planes that have landed is
                    # equal to the total number of planes, we can stop the simulation
                    self.simulation_done.append(plane_has_landed)
                    continue
                updated_hitbox = plane.move(
                    delta_time, self.towers_coordinates, self.towers_radius
                )  # Again, let's append our hitbox to the hitbox list
                print("my_radar: Appending hitbox to hitbox list...")
                self.sprites.append(
                    plane.sprite
                ) if plane.sprite not in self.sprites else 0 == 0
                self.hitbox_list.append(updated_hitbox)
                print("my_radar: Hitbox appended to hitbox list successfully!")
        # If all the planes have landed --- we exit the simulation
        if len(plane_conflines) == len(self.simulation_done):
            EndSimulation()
        print(self.simulation_done)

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
    window = Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, resizable=True)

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
