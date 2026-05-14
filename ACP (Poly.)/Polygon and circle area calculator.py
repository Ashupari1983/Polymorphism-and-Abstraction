class square():

    def __init__(self, side):
        self.side = side

    def area(self):
        print(self.side**2)

class rectangle():

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print(self.length*self.breadth)

class parallelogram():

    def __init__(self, length, height):
        self.length = length
        self.height = height

    def area(self):
        print(self.length*self.height)

class circle():

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print(3.14*self.radius**2)

class triangle():

    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        print(0.5*self.base*self.height)

ob1 = square(6)
ob2 = rectangle(3,9)
ob3 = parallelogram(2,7)
ob4 = circle(5)
ob5 = triangle(4,8)

for i in (ob1 ,ob2 ,ob3 ,ob4 ,ob5):
    i.area()