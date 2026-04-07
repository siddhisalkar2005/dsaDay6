# import sys
# class Stack:
#     def __init__(self,stacksize):
#         self.stacklist=[]
#         self.stacksize=stacksize#stack created
    
#     def isFull(self):
#         if len(self.stacklist)==self.stacksize:
#             return True
#         else:
#             return False
    
#     def push(self,value):
#         if self.isFull():
#             print("stack is full")
#         else:
#             self.stacklist.append(value)
    
    
#     def displayStack(self):
#         print("---------------------")
#         print(self.stacklist)
#         print("----------------------")
    
#     def isEmpty(self):
#         if self.stacklist==[]:
#             return True
#         else:
#             return False
        
#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty:")
#         else:
#             return self.stacklist.pop()
    
#     def deleteStack(self):
#         self.stacklist=None
#         return"stack is deleted"
        
#     def peek(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stacklist[-1]
        
# size=int(input("enter the size of stack:"))
# stackobj=Stack(size)
# while True:
    
#     print("1.push element in stack:")
#     print("2.Display stack element:")
#     print("3.stack is empty:")
#     print("4.pop operation:")
#     print("5.delete stack:")
#     print("6.peek operation:")
#     print("7.Exit")

#     choice=int(input("enter your choice:"))
    
#     if choice==1:
#         val=int(input("enter value for stack:"))
#         stackobj.push(val)
    
#     elif choice==2:
#         stackobj.displayStack()
#     elif choice==3:
#         print(stackobj.isEmpty())
#     elif choice==4:
#         print(stackobj.pop())
#     elif choice==5:
#         print(stackobj.deleteStack())
#     elif choice==6:
#         print(stackobj.peek())
#     elif choice==7:
#         sys.exit()  



# #game Top of tower 
#Tower of Hanoi
import time

# Initial rods
A = [3, 2, 1]
B = []
C = []

def display(step):
    print(f"A= {A}    B= {B}    C= {C}")
    print(f"Pass {step} Completed--------------------")
    time.sleep(1)


print("Initial State:")
display(0)

# Step 1
C.append(A.pop())
display(1)

# Step 2
B.append(A.pop())
display(2)

# Step 3
B.append(C.pop())
display(3)

# Step 4
C.append(A.pop())
display(4)

# Step 5
A.append(B.pop())
display(5)

# Step 6
C.append(B.pop())
display(6)

# Step 7
C.append(A.pop())
display(7)

print("Final State:")
display("Done")







