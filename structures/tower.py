# This is a class that represents the tower entity in the simulation


class Tower:
    def __init__(self, sprite, safe_zone, position, radius):
        # Tells us about the position of the tower on the canvas
        self.posx = position[0]
        self.posy = position[1]
        # Represents the radius of the safe zone around the tower
        self.radius = radius
        # Represents the sprite of the tower
        self.sprite = sprite
