class Student:
    obj=None
    def __new__(cls,n):
        if cls.obj is None:
            cls.obj=super().__new__(cls)
        return cls.obj

    def __init__(self,n):
        self.n=n

    def show(self):
        print("Name:",self.n)
        
a=Student("Sri")
b=Student("Harsha")
a.show()
b.show()
print(a is b)
print(id(a))
print(id(b))