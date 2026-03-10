from abc import ABC, abstractmethod
class AbstractShape(ABC):
    def print(self,x):
        print("This is a shape", x)
    @abstractmethod
    def area(self):
        print("Inside abstract method area")

class TestClass(AbstractShape):
    def area(self):
        print("Inside test class area")

obj=TestClass()
obj.print("Circle")
obj.area()