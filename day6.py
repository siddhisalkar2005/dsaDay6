#write a program to compress string by replacing consecutive charcter with therir counts
# str1 = "aaabbbcccc"
# freq = {}
# for ch in str1:
#     if ch in freq:
#         freq[ch] += 1
#     else:
#         freq[ch] = 1
# str2 = ""
# for key in freq:
#     str2 = str2 + key + str(freq[key])
# print(str2)


# #reverse words in string
#    #str1[start : end : step]

# str1 = "Hello World"

# str2 = str1.split()

# for word in str2[::-1]:
#     print(word, end=" ")

#**************************************************************************************************

#abstraction
# from abc import ABC, abstractmethod  
# class Help4code(ABC): # abstract class  
#     @abstractmethod # decorator  
#     def training(self):# abstract method  
#         pass  
       
#     @abstractmethod   # abstract method  
#     def placement(self):  
#         pass  
  
# class Ashish(Help4code):  
#     def training(self):  
#         print('C , C++ , Java')  
#     def placement(self):  
#         print("Java placement")  
  
# class Ankush(Help4code):  
#     def training(self):  
#         print("Python | Django")  
#     def placement(self):  
#         print("Python placement students")  
  
# class Prashant(Help4code):  
#     def training(self):  
#         print("Machine learning")  
#     def placement(self):  
#         print("Data science placement")  
  
# obj1 = Ashish()  
# obj1.training()  
# obj1.placement()  
  
# obj2 = Ankush()  
# obj2.training()  
# obj2.placement()  
  
# obj3 = Prashant()  
# obj3.training()  
# obj3.placement()

#**********
# from abc import ABC,abstractmethod
# class Irctc(ABC):
#     @abstractmethod
#     def bookTicket(self):
#         pass
# class MakeMyTrip(Irctc):
#     def bookTicket(self):
#         print("============================")
#         print("Welcome To MakeMyTrip.com   ")
#         source   =input("enter a source station name:")
#         destination=input("enter destination  name:")
#         date=input("enter date:")
#         print("==============================")

# class GoIbibo(Irctc):
#     def bookTicket(self):
#         print("============================")
#         print("Welcome To GoIbibo.com   ")
#         source   =input("enter a source station name:")
#         destination=input("enter destination  name:")
#         date=input("enter date:")
#         print("==============================")

# class Yatra(Irctc):
#     def bookTicket(self):
#         print("============================")
#         print("Welcome To Yatra.com   ")
#         source   =input("enter a source station name")
#         destination=input("enter destination  name:")
#         date=input("enter date:")
#         print("==============================")

# m = MakeMyTrip()  
# m.bookTicket()  
# g = GoIbibo()  
# g.bookTicket()  
# y = Yatra()  
# y.bookTicket()

        

#Encapsulation
# '''_a(protected)
# __a(private)'''



# class Base:#parent class
#     def __init__(self):
#         print("parent class constructer called")
#         self.a="prashant"#public data member
#         self.__c="Ashish"#private member
# #creating a derived class/child class
# class Derived(Base):#child class
#     def __init__(self):
#         #calling constructer 
#         Base.__init__(self)#parent class call
#         # print("calling private member of base class:")
#         # print(self.a)
#         # print(self.__c)
# # obj1=Derived()
# # print(obj1.a)
# # print(obj1.__c)#private class
# obj2=Base()
# print(obj2.a)#accessible
# print(obj2.__c)#not accessible


#check the protected



# class Rbi:
#     # declaration public method
#     def publicPolicy(self):
#         print("check the public policy of Rbi")

#     def __privatePolicy(self):
#         print("there are some private policy not accessible")


# class Sbi(Rbi):
#     def __init__(self):  # first sbi class const called
#         Rbi.__init__(self)  # second parent class constr called

#     def callingPublicMethod(self):  # fixed spelling
#         print("\nInside Child class")
#         self.publicPolicy()

#     def callingPrivateMethod(self):  # fixed spelling
#         self._Rbi__privatePolicy()   # corrected access
# obj1=Sbi()
# obj1.callingPublicMethod()
# obj1.callingPrivateMethod()
# obj1.publicPolicy()
# obj1.__privatePolicy()
# obj1.privatePolicy()
# obj2=Rbi()
# obj2.publicPolicy()
# obj2.privatePolicy()
# obj2=Rbi()
# obj2.publicPolicy()
# obj2._Rbi__privatePolicy

# 
# nums = [5, 2, 7, 8, 1, 4, 3, 6]

# even = []
# odd = []


# for i in nums:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)

# result = even + odd

# print(result)