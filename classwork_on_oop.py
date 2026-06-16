"""""
Create a class of animal and give it all attributes you think it has.
    """
#Attributes
    
class Animal_1:
    name = "Goat"
    sound = "Bleet"
    habitat = "Farms"
    
class Animal_2:
    name = "Whale"
    sound = "Singing"
    habitat = "Sea"
    
print(Animal_1, Animal_2)

class Animal:
    def __init__(self, name, no_of_legs) -> None:
        self.name = name.self.no_of_legs
        
# Inheritance

class Dog(Animal):
    pass

my_dog = Dog(name="Tig", no_of_legs=4)
print(my_dog.no_of_legs)
        