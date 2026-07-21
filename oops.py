# class A:
#     def __init__(self,name,age,gender):
#         self.name=name
#         self.age=age
#         self.gender=gender
# a1=A("manasa",21,"female")
# a2=A("chitti",21,"female")
# print(a1.name)
# print(a2.age)
# print(a2.gender)

# from abc import ABC,abstractmethod
# class BankAccount(ABC):
#     def __init__(self,balance):
#         self.__balance=balance
#         def deposit(self,amount):
#             self.__balance+=amount
#         def withdraw(self,amount):
#             self.__balance-=amount
#         def getBalance(self):
#             return self.__balance
#         @abstractmethod
#         def interestcalc(self):
#             pass
# class SavingAccount(BankAccount):
#     def interstcalc(self):
#         return self.__balance*0.05

# polymorphism:
class Animal:
    print("Animal Sound")
class Dog(Animal):
    def sound(self):
        print("woof")
class Cat(Animal):
    def sound(self):
        print("Meow")