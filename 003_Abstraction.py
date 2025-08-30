class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    # Hides all the internal implementations from the end user.
    def start(self):
        self.clutch = True
        self.acc = True
        print("Car stated...")

car1 = Car()
car1.start()