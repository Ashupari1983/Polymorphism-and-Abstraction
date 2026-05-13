class dog():

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("Bark")

    def info(self):
        print(f"Hi! I am a dog, my name is {self.name} and I am {self.age} years old.")

class cat:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("Meow")

    def info(self):
        print(f"Hi! I am a cat, my name is {self.name} and I am {self.age} years old.")

ob1 = dog("Ellie", 3)
ob2 = cat("Snow", 2)

for i in (ob1,ob2):
    i.make_sound()
    i.info()