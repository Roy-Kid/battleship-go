class ShipSprite:
    def __init__(self, x=300, y=220, width=45, height=90):
        self.x, self.y = x, y
        self.width, self.height = width, height
        self.angle = 0

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def rotate(self):
        self.angle += 90
