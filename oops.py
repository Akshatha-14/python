class Student:
    name="karan"#class atribute
s1=Student()
print(s1.name)
s1.name="Akshatha"
print(s1.name)

#constructor usuage
class Student1:
    #parametrized constructer
    def __init__(self,fullname):#fulname=attriburte def__init__(self) = default constructor
        self.name=fullname #object attribute
        print("adding Student")
s2=Student1("Leo")
print(s2.name)


#methods
class Details:
    college="SDMIT"
    def welcome(self,fullname):
        self.name=fullname
        print("welcome",self.name,"hi")
    def get_marks(self,marks):
        self.marks=marks
        return self.marks
d1=Details()
d1.welcome("Karan")
print(d1.get_marks(100),d1.college)



class Details1:
    college="SDMIT"
    def __init__(self,fullname,marks):
        self.name=fullname
        self.marks=marks
    def welcome(self):
        print("welcome",self.name,"hi")
    def get_marks(self):
        return self.marks
    
k1=Details1("Akshatha",99)
k1.welcome()
print(k1.get_marks(),k1.college)





