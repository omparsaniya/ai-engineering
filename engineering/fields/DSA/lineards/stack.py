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



# 2. Infix to Postfix Conversion using Stack
class InfixToPostfix:
    def __init__(self):
        self.stack = []
        self.precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '%': 2, '^': 3}
        self.right_associative = {'^'}

    def is_empty(self):
        return len(self.stack) == 0

    def peek(self):
        return self.stack[-1] if not self.is_empty() else None

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        return self.stack.pop() if not self.is_empty() else None

    def is_operand(self, ch):
        return ch.isalnum()

    def convert(self, expression):
        self.stack = []
        output = []

        for ch in expression:
            if ch == ' ':
                continue

            if self.is_operand(ch):
                output.append(ch)

            elif ch == '(':
                self.push(ch)

            elif ch == ')':
                while not self.is_empty() and self.peek() != '(':
                    output.append(self.pop())
                if self.is_empty():
                    raise ValueError("Mismatched parentheses: missing '('")
                self.pop()

            elif ch in self.precedence:
                while (not self.is_empty() and self.peek() != '(' and
                       (self.precedence[self.peek()] > self.precedence[ch] or
                        (self.precedence[self.peek()] == self.precedence[ch]
                         and ch not in self.right_associative))):
                    output.append(self.pop())
                self.push(ch)

            else:
                raise ValueError(f"Invalid character: {ch}")

        while not self.is_empty():
            if self.peek() == '(':
                raise ValueError("Mismatched parentheses: missing ')'")
            output.append(self.pop())

        return ''.join(output)


def main():
    converter = InfixToPostfix()
    print("Infix to Postfix Converter")
    print("Supported operators: + - * / % ^ and ( )")
    print("Type 'exit' to quit.\n")

    while True:
        expression = input("Enter infix expression: ").strip()

        if expression.lower() == 'exit':
            print("Goodbye!")
            break

        if not expression:
            print("Please enter an expression.\n")
            continue

        try:
            result = converter.convert(expression)
            print(f"Postfix expression: {result}\n")
        except ValueError as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()


