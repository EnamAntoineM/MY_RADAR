from arcade import SpriteList, Sprite, load_texture
from arcade.shape_list import create_ellipse_outline as SafeZone
from arcade.shape_list import ShapeElementList as SafeZoneList
from arcade.types import Color
from src.constants import TOWER_IMG_PATH, SAFE_ZONE_BORDER_WIDTH
from structures.tower import Tower
from numpy import array


def setup_towers(tower_conflines):
    print("my_radar: Setting up tower structs...")
    # First thing we'd want to do is to create the tower texture --- we only need one since all the towers look the same
    print("my_radar: Creating the tower texture...")
    tower_texture = load_texture(TOWER_IMG_PATH)
    # We are taking a bit of a shortcut here --- we are supposed to check whether the path is valid beforehand
    print("my_radar: Tower texture created successfully!")
    # Next up are tower sprite, safe zone and tower class lists
    print("my_radar: Creating tower sprite list...")
    tower_sprite_list = SpriteList()
    print("my_radar: Tower sprite list created successfully!")

    print("my_radar: Creating safe zone list...")
    safe_zone_list = SafeZoneList()
    print("my_radar: Safe zone list created successfully!")

    print("my_radar: Creating tower class list...")
    tower_class_list = []
    print("my_radar: Tower class list created successfully!")

    for line in tower_conflines:
        # This one is rather simple --- we will first get the coordinates and radius of the tower
        position = array([line[0], line[1]])
        pos_x = line[0]
        pos_y = line[1]
        radius = line[2]

        # Next create the sprite
        print("my_radar: Creating tower sprite...")
        tower_sprite = Sprite(tower_texture, center_x=pos_x, center_y=pos_y)
        print("my_radar: Tower sprite created successfully!")
        # Now append to tower sprite list
        print("my_radar: Appending sprite to tower sprite list...")
        tower_sprite_list.append(tower_sprite)
        print("my_radar: Sprite tower appended to tower sprite list successfully!")

        # Let's now create the safe zone area
        print("my_radar: Creating the safe zone area...")
        safe_zone = SafeZone(
            center_x=pos_x,
            center_y=pos_y,
            width=radius * 2,
            height=radius * 2,
            border_width=float(SAFE_ZONE_BORDER_WIDTH),
            color=Color(0, 0, 255),
        )
        print("my_radar: Safe zone area created successfully!")
        # Then, append the safe zone to the safe zone list
        print("my_radar: Appending the safe zone to the safe zone list...")
        safe_zone_list.append(safe_zone)
        print("my_radar: Safe zone appended to the safe zone list successfully!")

        # Finally, we initialize the tower class and append it to the tower class list
        print("my_radar: initializing tower class...")
        tower = Tower(
            sprite=tower_sprite, safe_zone=safe_zone, position=position, radius=radius
        )
        print("my_radar: Tower initialized successfully!")
        print("my_radar: Appending tower class to tower class list...")
        tower_class_list.append(tower)
        print("my_radar: Tower class appended to tower class list successfully!")

    print("my_radar: Tower structs set up successfully!")
    return tower_sprite_list, safe_zone_list, tower_class_list
