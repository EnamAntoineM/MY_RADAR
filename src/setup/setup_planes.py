from numpy import array, atan2, pi
from numpy.linalg import norm
from arcade import SpriteList, Sprite, load_texture
from arcade.shape_list import create_rectangle_outline as Hitbox
from arcade.types import Color
from src.constants import (
    PLANE_IMG_PATH,
    HITBOX_HEIGHT,
    HITBOX_WIDTH,
    HITBOX_BORDER_WIDTH,
)
from structures.plane import Plane
from arcade.shape_list import ShapeElementList as HitboxList


def setup_planes(plane_conflines, tower_conflines):
    print("my_radar: Setting up plane structs...")

    # First thing we'd want to do is to create the plane texture --- we only need one since all the planes look the same
    print("my_radar: Creating the plane texture...")
    plane_texture = load_texture(PLANE_IMG_PATH)
    # We are taking a bit of a shortcut here --- we are supposed to check whether the path is valid beforehand
    print("my_radar: Plane texture created successfully!")

    # Now let's create the plane sprite list
    print("my_radar: Creating plane sprite list...")
    plane_sprite_list = SpriteList()
    print("my_radar: Plane sprite list created successfully!")

    # Next up is the list of ShapeElementList we call hitbox list to hold of all the hitboxes
    print("my_radar: Creating hitbox list...")
    hitbox_list = HitboxList()
    print("my_radar: Hitbox list created successfully!")

    # Finally, we need to create a list that will hold our plane classes
    plane_class_list = []
    for line in plane_conflines:
        # We are going to make the initial position and destination numpy arrays for ease of computation
        current_pos = array([line[0], line[1]])
        destination = array([line[2], line[3]])
        speed = line[4]
        ttl = line[5]

        # Now, let's calculate the angle the plane's sprite should rotate to point the tower it's flying towards
        print("my_radar: Calculating plane rotation angle...")
        displacement_vec = destination - current_pos
        rotation_angle_rad = atan2(displacement_vec[1], displacement_vec[0])
        # The sprite method takes degrees so we convert the angle to degree
        # you have to negate the angle since python arcade treats angle as clockwise whereas atan2 treats them counterclockwise
        rotation_angle = -(rotation_angle_rad * 180) / pi
        print("my_radar: Plane rotation angle calculated successfully!")

        # We will also need a unit vector to control the movement of the plane
        print("my_radar: Calculating the unit vector...")
        unitvec = displacement_vec / norm(displacement_vec)
        print("my_radar: Unit vector calculated successfully!")

        # We can now create the sprite
        print("my_radar: Creating the plane sprite...")
        plane_sprite = Sprite(
            plane_texture,
            center_x=current_pos[0],
            center_y=current_pos[1],
            angle=rotation_angle,
        )
        print("my_radar: Plane sprite created successfully!")
        if line[-1] == 0:
            # Let's now add the sprite created to our plane sprite list but only if the plane is ready to leave
            print("my_radar: Appending plane sprite to plane sprite list...")
            plane_sprite_list.append(plane_sprite) if line[-1] == 0 else 0 == 0
            print("my_radar: Plane sprite appended to plane sprite list successfully!")

            # We need to create the rectangle representing the hitbox around the planes
            print("my_radar: Creating plane hitbox...")
            hitbox = Hitbox(
                center_x=current_pos[0],
                center_y=current_pos[1],
                width=HITBOX_WIDTH,
                height=HITBOX_HEIGHT,
                color=Color(0, 255, 0),
                border_width=HITBOX_BORDER_WIDTH,
            )
            print("my_radar: Plane hitbox created successfully!")
            # Again, let's append our hitbox to the hitbox list
            print("my_radar: Appending hitbox to hitbox list...")
            hitbox_list.append(hitbox)
            print("my_radar: Hitbox appended to hitbox list successfully!")

        # It is time to initialize our list of plane classes
        print("my_radar: Initializing plane class...")
        plane = Plane(
            sprite=plane_sprite,
            current_pos=current_pos,
            destination=destination,
            speed=speed,
            ttl=ttl,
            unitvec=unitvec,
        )
        print("my_radar: Plane class initialized successfully!")
        # Finally, we will append the created class to the plane class list
        print("my_radar: Appending the created class to the plane class list...")
        plane_class_list.append(plane)
        print("my_radar: Plane class appended to the plane class list successfully!")
    print("my_radar: Plane structs set up successfully!")
    return plane_sprite_list, hitbox_list, plane_class_list
