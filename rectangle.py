class Rectangle:
    def __init__(self, width, height, x=0, y=0):
        self.width = width
        self.height = height
        self.x = x
        self.y = y

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return self.width * 2 + self.height * 2

    def is_square(self):
        return self.width == self.height

    def set_position(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def contains(self, px, py):
        inside_lower = py >= self.y
        inside_upper = py <= (self.y + self.height)
        inside_left = px >= self.x
        inside_right = px <= (self.x + self.width)
        return inside_lower and inside_upper and inside_left and inside_right

    def __repr__(self):
        return f"Rectangle(width={self.width},height={self.height},x={self.x},y={self.y})"

if __name__ == "__main__" :
    r = Rectangle(4, 4, x=5, y=10)
    print(r)

    print("És un rectangle?", "Sí" if r.is_square() else "No")

    r.set_position(2, 2)
    print(r)

    r.move(-1, 3)
    print(r)

    p = (-1, 5)
    print(f"Està el punt ({p[0]},{p[1]}) dins del rectangle?", "Sí" if r.contains(*p) else "No")