class Student:
    def __init__(self,id,name,age,grade):
        self.id=id
        self.name=name
        self.age=age
        self.grade=grade
    def __str__(self):
        return f" ID: {self.id} | Name: {self.name} | Age: {self.age} | Grade: {self.grade}"

ca=Student(1,'Muthuvel',22,"A")
print(ca)
        
        