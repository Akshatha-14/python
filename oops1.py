class Student:
    def __init__(self,marks,fullname):
        self.marks=marks
        self.name=fullname
    def average(self):
        average1=sum(self.marks)/len(self.marks)
        self.average=average1
        if self.average>=80:
            print("Congratulations",self.name,"your score is",self.average)
        elif self.average>=35 and self.average<=79:
            print("Good Try",self.name,"your score is",self.average)
        else:
            print("I am Sorry",self.name,"your score is",self.average,":Fail")
s1=Student([67,67,67],"Akshatha")
(s1.average())



#static method
class Student1:
    @staticmethod #Static method
    def welcome():
        print("Welcome to SDMIT")
q1=Student1()
q1.welcome()


#abstraction
class Car:
    def __init__(self):
        self.acc=False
        self.brake=False
        self.clutch=False
    def start(self):
        self.brake=True
        print("car Started..........")
c1=Car()
c1.start()

#inheritance  ----- single inheritance
class Toyota(Car):
    def __init__(self,name):
        self.name=name
    @staticmethod
    def kick():
        print("kick start")
t1=Toyota("fortuner")
print(t1.name)
t1.start()

#---muti inheritance
class Fortuner(Toyota):
    def __init__(self,type,model):
        self.type=type
        self.model=model
w1=Fortuner("SUV","2020")
print(w1.type,w1.model)
w1.kick()

#-----multiple inheritance
class A:
    def method1(self):
        print("method 1")
class B:
    def method2(self):
        print("method 2")

class C(A,B):
    def method3(self):
        print("method 3")
c1=C()
c1.method1()
c1.method2()
c1.method3()



class Account:
    account_no="2aert567890"
    def __init__(self,balance):
        self.balance=balance
    def transaction_debit(self,money):
        self.debit=money
        self.balance=self.balance-self.debit
        print("$",self.debit,"has been debited from account no.",self.account_no,"balance:",self.balance)
    def transaction_credit(self,money):
       self.credit=money
       self.balance=self.balance+self.credit
       print("$",self.credit,"has been credited from account no.",self.account_no,"balance:",self.balance)
a1=Account(50000)
a1.transaction_debit(10000)
a1.transaction_credit(5000)


#---super
class Bike(Fortuner,Car):
    name="jjjj"
    @classmethod#class method decorator
    def Changename(cls,name):
        cls.name=name
    def __init__(self):
        super().__init__("2020","fortuner")
        super().start()
b1=Bike()
print(b1.type,b1.model)
print(b1.name)
b1.Changename("k")
print(b1.name)


#@property decorator
class Student1:
    def __init__(self,phy,chem,maths):
        self.phy=phy
        self.chem=chem
        self.maths=maths
        #self.percentage=str((self.phy+self.chem+self.maths)/3) + "%"
    #def calcPercentage(self):
        #self.percentage=str((self.phy+self.chem+self.maths)/3) + "%"
    @property
    def percentage(self):
        return str((self.phy+self.chem+self.maths)/3) + "%"
d1=Student1(67,90,90)
print(d1.percentage)

d1.phy=90
print(d1.percentage)










class Complex:
    def __init__(self,real,img):
        self.img=img
        self.real=real
    def concat(self):
        print(self.real,"i +",self.img,"j")
    def __add__(self,num2):##dunder function
        newreal=self.real+num2.real
        newimg=self.img+num2.img
        return Complex(newreal,newimg)
l1=Complex(2,9)
l1.concat()  

l2=Complex(5,6)
l2.concat()

l3=l1+l2
l3.concat()



#practice


class Circle():
    def __init__(self,radius):
        self.radius=radius

    def Area(self):
        return 3.14159*(self.radius)**2
    
    def Perimeter(self):
        return 2*3.14159*(self.radius)


g1=Circle(2)
print(g1.Area())
print(g1.Perimeter())


class Employee:
    def __init__(self,name,role,dept,salary):
        self.name=name
        self.dept=dept
        self.salary=salary
        self.role=role
    def showDetails(self):
        print(self.name,"has a role of",self.role,"working in department of",self.dept,"having salary of",self.salary)
t1=Employee("Akshatha","Software Engineer","AI",50000)
t1.showDetails()

class Engineer(Employee):
    def __init__(self,age):
        self.age=age
        print("Age of Engineer is",self.age)
        super().__init__("John","Software Engineer","AI",50000)
        super().showDetails()
       
e1=Engineer(23)

class Order():
    def __init__(self,item,price):
        self.price=price
        self.item=item
    def __gt__(self,order2):
        if self.price>order2.price:
            return True
        else:
            return False
o1=Order("Chips",20)
o2=Order("Biscuits",90)

print(o1>o2)