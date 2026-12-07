# IN THIS FILE WE WILL DISCUSS AND IMPLEMENT STACK AND DIFFERENT TYPE OF STACK USING CLASS AND FUNCTIONAL PROGRAMMING APPROACH

#1. Simple Stack Implementation using Class
class Stack:
    def __init__(self):
        self.size = 10
        self.stack = [None] * self.size
        self.top = -1

    def push(self,item):
        if self.top>=self.size:
            print("Stack Overflow")
        else:
            self.top+=1
            self.stack[self.top]=item

    def pop(self):
        if self.top==-1:
            print("Stack Underflow")
        else:
            item = self.stack[self.top]
            self.top-=1
            return item
    def peek(self):
        if self.top==-1:
            print("Stack is empty")
        else:
            return self.stack[self.top]
    def change(self,position,item):
        if position>self.top:
            print("Invalid position")
        else:
            self.stack[position]=item
    def display(self):
        if self.top==-1:
            print("Stack is empty")
        else:
            for i in range(self.top,-1,-1):
                print(self.stack[i])


print("Stack Implementation using Class")
while True:
    choice = int(input("Enter your choice:\n1. Push\n2. Pop\n3. Peek\n4. Change\n5. Display\n6. Exit\n"))
    if choice==1:
        item = int(input("Enter the item to push: "))
        Stack.push(item)
    elif choice==2:
        print("Popped item is: ",Stack.pop())
    elif choice==3:
        print("Top item is: ",Stack.peek())
    elif choice==4:
        position = int(input("Enter the position to change: "))
        item = int(input("Enter the new item: "))
        Stack.change(position,item)
    elif choice==5:
        Stack.display()
    elif choice==6:
        break
    else:
        print("Invalid choice")
        break

