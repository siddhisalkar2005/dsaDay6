#**Stack**# implemention without size limit,with limit 
#output show in horizontaly
# import sys
# class Stack:
#     def __init__(self):
#         self.stacklist=[]#stack created
    
#     def push(self,value):
#         self.stacklist.append(value)
    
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



# stackobj=Stack()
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


import sys

class Stack:
    def __init__(self):
        self.stacklist = []  # stack created
    
    def push(self, value):
        self.stacklist.append(value)
    
    def displayStack(self):
        print("---------------------")
        if self.isEmpty():
            print("Stack is empty")
        else:
            # vertical display (top to bottom)
            for i in range(len(self.stacklist)-1, -1, -1):
                print(self.stacklist[i])
        print("----------------------")
    
    def isEmpty(self):
        if self.stacklist == []:
            return True
        else:
            return False
        
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        else:
            return self.stacklist.pop()
    
    def deleteStack(self):
        self.stacklist = []   # fixed (not None)
        return "Stack is deleted"
        
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        else:
            return self.stacklist[-1]


stackobj = Stack()

while True:
    print("\n1. Push element in stack")
    print("2. Display stack elements")
    print("3. Check stack is empty")
    print("4. Pop operation")
    print("5. Delete stack")
    print("6. Peek operation")
    print("7. Exit")

    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        val = int(input("Enter value for stack: "))
        stackobj.push(val)
    
    elif choice == 2:
        stackobj.displayStack()
    
    elif choice == 3:
        print(stackobj.isEmpty())
    
    elif choice == 4:
        print(stackobj.pop())
    
    elif choice == 5:
        print(stackobj.deleteStack())
    
    elif choice == 6:
        print(stackobj.peek())
    
    elif choice == 7:
        sys.exit()
    
    else:
        print("Invalid choice")
