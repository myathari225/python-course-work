
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area_calculation(self):
        pass
    @abstractmethod
    def perimeter_calculation(self):
        pass
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area_calculation(self):
        return self.length*self.breadth
    def perimeter_calculation(self):
        return 2*(self.length+self.breadth)
r=Rectangle(10,4)
area=r.area_calculation()
perimeter=r.perimeter_calculation()
print(f"area of Rectangle is {area} and perimeter is {perimeter}")