class BMW:
    def start_engine(self):
        print("BMW engine roars to life with a smooth purr.")

class Ferrari:
    def start_engine(self):
        print("Ferrari engine explodes with a fiery growl.")

# Polymorphism in action
def ignite_engine(car):
    car.start_engine()

# Create instances
bmw_car = BMW()
ferrari_car = Ferrari()

# Call the same method on different objects
ignite_engine(bmw_car)
ignite_engine(ferrari_car)