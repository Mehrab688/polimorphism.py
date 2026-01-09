'''
from abc import ABC, abstractmethod

class Absclass(ABC):
    
    
    def print(self,x):
        print("Passed value: ",x)
        
        
    @abstractmethod
    def task(self):
        print("we are inside absclass task")
        
        
class test_class(absclass):
    def task(self):
        print("Wevae=re inside absclass task")
        
test_obj = test_class()
test_obj.task()
test_obj.print(100)

'''
class square:
    
    def __init__(self,side):
        self.side = side
        
    def area(self):
        print("My area is: ", self.side**2)
        
class circle:
    
    def __init__(self,radius):
        self.radius = radius
        
    def area(self):
        print("My area is :",3.14*self.radius)
        
osquare = square(5)
ocircle = circle(5)

for shape in (osquare,ocircle):
    shape.area()

        





class Bangladesh:
    def  capital(self):
        print("Dhaka")
        
    def language(self):
        print("bangla")
        
        



class USA:
    def  capital(self):
        print("Washington D.C")
        
    def language(self):
        print("English")
        
obj_bd = Bangladesh()
obj_usa=USA()

for country in (obj_bd, obj_usa):
    country.capital()
    country.language()


