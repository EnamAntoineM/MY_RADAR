# This is a class that represents the plane entity in the simulation


class Plane:
    def __init__(self, sprite, hitbox, current_pos, destination, speed, ttl, unitvec):
        # Tells us about the position of the plane on the canvas --- is the initial position at initialization
        self.cpx = current_pos[0]
        self.cpy = current_pos[1]
        # Tells us the coordinates of the destination tower
        self.destx = destination[0]
        self.desty = destination[1]
        # Tells us the speed in frame per second at which the plane shall move
        self.speed = speed
        # Tells us the Time To Leave of the plane --- a countdown
        self.ttl = ttl
        # This will hold the sprite of the plane --- different for every plane because for example every plane has a different rotation angle
        self.sprite = sprite
        # This is the hitbox, the, by default, 20x20 rectangle drawn around every plane
        self.hitbox = hitbox
        # Here we are determining the unit vector of the displacement
        self.unitvec = unitvec
