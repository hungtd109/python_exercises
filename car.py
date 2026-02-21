class Car:
    def __init__(self, speed=0):
        self.speed = speed
        self.odometer = 0
        self.time = 0
    
    def accelerate(self):
        self.speed += 5
    
    def brake(self):
        if self.speed >= 5:
            self.speed -= 5
        else:
            self.speed = 0

    def step(self):
        self.odometer += self.speed
        self.time += 1
    
    def average_speed(self):
        return self.odometer / self.time
    
if __name__ =='__main__':
    mycar = Car()
    while True:
        action = input("[A]ccelerate, [B]rake, "
                        "show [O]dometer, or show average [S]peed?").upper()
        if action not in ("ABOS") or len(action) != 1:
            print("ERROR!!!")
            continue
        if action == 'A':
            mycar.accelerate()
            print("Accelerating...")
        elif action == 'B':
            mycar.brake()
            print("Braking...")
        elif action == 'O':
            print("{} km".format(mycar.odometer))
        elif action == 'S':
            print("{} kph".format(mycar.average_speed()))
    
        mycar.step()