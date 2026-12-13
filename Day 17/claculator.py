class calculator:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def addition(self):
        return self.x + self.y
    def subtraction(self):
        return self.x - self.y
    def multiplication(self):
        return self.x * self.y
    def division(self):
        if self.y == 0:
            print("Division with zero is not possible")
        else:
            return self.x / self.y
c=calculator(10,20)
a=c.addition()
print(c.x, c.y)
print(a)
s=c.subtraction()
print(s)
m=c.multiplication()
print(m)
d=c.division()
print(d)
