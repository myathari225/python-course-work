#METHOD OVERRIDING
#RECTANGLE AREA
# #class Rectangle:
    #def calculating_area(self):
       # print("calculating the area")
#class Rectangle(Rectangle):
    #def area(self,length,breadth):
        #print("area of rectangle:",length*breadth)
#r=Rectangle()
#r.area(10,5)
#SQUARE AREA
#class Square:
   # def calculating_area(self):
        #print("calculating the area")
#class Square(Square):
   # def area(self,side):
        #print("area of Square:",side*side)
#S=Square()
#S.area(10)

#class Triangle:
    #def calculating_area(self):
        #print("calculating the area")
#class Triangle(Triangle):
    #def area(self,base,height):
        #print("area of Triangle:",0.5*base*height)
#t=Triangle()
#t.area(10,3)

class SBI:
    def Calculate_interst(self):
        print("calculating the interset")
class Triangle(SBI):
    def area(self,base,height):
        print("area of Triangle:",0.5*base*height)
t=Triangle()
t.area(10,3)



