# talking about methods

class Car():
    
    # used to intialize attributes used in the class
    def __init__(self, name, brand, no_of_tyres):
        self.name = name
        self.brand = brand
        self.no_of_tyres = no_of_tyres
        
    def accelerate(self):
        print(f"{self.name}) is Accelerating................")
        

Ferrari = Car(name="Favour's Ferrari", brand="Mobile Car", no_of_tyres=4)
print(Ferrari.accelerate())

print(Ferrari.name)


print(Ferrari.no_of_tyres)