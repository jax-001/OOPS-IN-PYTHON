class Student:
    def __init__(self, Name, mark):
        self.Name = Name
        self.mark = mark

    @staticmethod
    def hello():
        print("Hello welcome to our college")

    def printAvg(self):
        sum = 0
        for val in self.mark:
            sum += val
        print("Hi ", self.Name, " your avg score is: ", sum / 3)

s1 = Student("Biswajit", [45, 65, 34])
s1.printAvg()

s2 = Student("Rohit", [54, 87, 23])
s2.printAvg()
s2.hello()
        