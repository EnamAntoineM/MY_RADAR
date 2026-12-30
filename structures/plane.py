# This is a class that represents the plane entity in the simulation
from arcade.shape_list import create_rectangle_outline as Hitbox
from src.constants import (
    HITBOX_HEIGHT,
    HITBOX_WIDTH,
    HITBOX_BORDER_WIDTH,
)
from arcade.types import Color
from numpy.linalg import norm
from numpy import array


class Plane:
    def __init__(self, sprite, current_pos, destination, speed, ttl, unitvec):
        # Tells us about the position of the plane on the canvas --- is the initial position at initialization
        self.cpx = current_pos[0]
        self.cpy = current_pos[1]
        # Tells us the coordinates of the destination tower
        self.destx = destination[0]
        self.desty = destination[1]
        self.dest = array([self.destx, self.desty])
        # Tells us the speed in frame per second at which the plane shall move
        self.speed = speed
        # Tells us the Time To Leave of the plane --- a countdown
        self.ttl = ttl
        # This will hold the sprite of the plane --- different for every plane because for example every plane has a different rotation angle
        self.sprite = sprite
        # Here we are determining the unit vector of the displacement
        self.unitvec = unitvec

    def move(self, delta_time, towers_coordinates, towers_radius):
        # we want to move the plane by a certain amount at each iteration of the simulation
        # for 1s we want the plane move by its meter/s - but at one iteration the plane can update countless times
        # what we can do to control it, is checking the delta_time between the last frame and the current frame
        # then determine the amount by which the plane should move
        # okay we have done that now, but here there are no given x and y axis to make our plane move, hence we have to define
        # our own unit vectors so that when we multiply the unit vector by the amount the plane should move
        # it will only move by that much 1 * 0.1 = 0.1 in all directions. You understand that if it were not a unit vectors
        # the scaling would be bigger or smaller depending on what you set it to be
        # the delta_time is given to us by python arcade so we are going to use it
        moveby = delta_time * self.speed
        moveby_vector = moveby * self.unitvec

        if self.is_flying(delta_time):
            self.ttl = 0
            self.cpx += moveby_vector[0]
            self.cpy += moveby_vector[1]
            cp = array([self.cpx, self.cpy])
            self.sprite.center_x = self.cpx
            self.sprite.center_y = self.cpy

            # We need to create the rectangle representing the hitbox around the planes
            print("my_radar: Creating plane hitbox...")
            displacement_to_every_tower = towers_coordinates - cp
            distance_to_every_tower = norm(displacement_to_every_tower, axis=1)
            immunity_array = distance_to_every_tower <= (towers_radius + 10 * 2**0.5)
            indestructible = immunity_array.sum() != 0
            hitbox = Hitbox(
                center_x=self.cpx,
                center_y=self.cpy,
                width=HITBOX_WIDTH,
                height=HITBOX_HEIGHT,
                color=Color(0, 255, 0) if indestructible else Color(255, 0, 0),
                border_width=HITBOX_BORDER_WIDTH,
            )
            print("my_radar: Plane hitbox created successfully!")
            return hitbox

    # A helper function to determine whether the plane has landed
    # It doesn't do compare against 0 since we are dealing with floating point
    # So we are using a confidence interval of 5
    def has_landed(self):
        cp = array([self.cpx, self.cpy])
        return norm(cp - self.dest) <= 5

    # This is also a helper function to determine whether the plane should
    # appear on the canvas. Again uses a confidence interval but this time of 0.1
    # due to floating point arithmetic
    def is_flying(self, delta_time):
        print(self.ttl)
        if self.ttl <= 0.1:
            self.ttl = 0
            return True
        else:
            self.ttl -= delta_time
            return False
