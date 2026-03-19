class Dog:

    species = "Canis lupus familiaris"

    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

rex = Dog("Rex", 5, "German Shepherd")

print("My name is", rex.name)
print("I am", rex.age, "years old")
print("I am a", rex.breed)
    