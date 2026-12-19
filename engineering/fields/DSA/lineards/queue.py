# THIS IS PROGRAM FOR IMPLEMENTING QUEUE AND DIFFERENT TYPE OF QUEUE USING CLASS AND FUNCTIONAL PROGRAMMING APPROACH
#1. SIMPLE QUEUE IMPLEMENTATION USING CLASS
class Queue:
    def __init__(self):
        self.size = 10
        self.queue = [None] * self.size
        self.front = -1
        self.rear = -1

    def enqueue(self,item):
        if self.rear>=self.size-1:
            print("Queue Overflow")
        else:
            if self.front==-1:
                self.front=0
            self.rear+=1
            self.queue[self.rear]=item

    def dequeue(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue Underflow")
        else:
            item = self.queue[self.front]
            self.front+=1
            return item

    def peek(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue is empty")
        else:
            return self.queue[self.front]

    def display(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue is empty")
        else:
            for i in range(self.front,self.rear+1):
                print(self.queue[i])

#2. CIRCULAR QUEUE IMPLEMENTATION USING CLASS
class CircularQueue:
    def __init__(self):
        self.size = 10
        self.queue = [None] * self.size
        self.front = -1
        self.rear = -1

    def enqueue(self,item):
        if (self.rear+1)%self.size==self.front:
            print("Queue Overflow")
        else:
            if self.front==-1:
                self.front=0
            self.rear=(self.rear+1)%self.size
            self.queue[self.rear]=item

    def dequeue(self):
        if self.front==-1:
            print("Queue Underflow")
        else:
            item = self.queue[self.front]
            if self.front==self.rear:
                self.front=-1
                self.rear=-1
            else:
                self.front=(self.front+1)%self.size
            return item

    def peek(self):
        if self.front==-1:
            print("Queue is empty")
        else:
            return self.queue[self.front]

    def display(self):
        if self.front==-1:
            print("Queue is empty")
        else:
            i=self.front
            while True:
                print(self.queue[i])
                if i==self.rear:
                    break
                i=(i+1)%self.size

#3. PRIORITY QUEUE IMPLEMENTATION USING CLASS
class PriorityQueue:
    def __init__(self):
        self.size = 10
        self.queue = [None] * self.size
        self.front = -1
        self.rear = -1

    def enqueue(self,item,priority):
        if self.rear>=self.size-1:
            print("Queue Overflow")
        else:
            if self.front==-1:
                self.front=0
            self.rear+=1
            self.queue[self.rear]=(item,priority)
            for i in range(self.rear,self.front,-1):
                if self.queue[i][1]<self.queue[i-1][1]:
                    self.queue[i],self.queue[i-1]=self.queue[i-1],self.queue[i]
                else:
                    break

    def dequeue(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue Underflow")
        else:
            item = self.queue[self.front]
            self.front+=1
            return item

    def peek(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue is empty")
        else:
            return self.queue[self.front]

    def display(self):
        if self.front==-1 or self.front>self.rear:
            print("Queue is empty")
        else:
            for i in range(self.front,self.rear+1):
                print(self.queue[i])


#4. TOWER OF HANOI IMPLEMENTATION USING FUNCTIONAL PROGRAMMING APPROACH
def tower_of_hanoi(n,source,destination,auxiliary):
    if n==1:
        print("Move disk 1 from source",source,"to destination",destination)
        return
    tower_of_hanoi(n-1,source,auxiliary,destination)
    print("Move disk",n,"from source",source,"to destination",destination)
    tower_of_hanoi(n-1,auxiliary,destination,source)


#5. Double Ended Queue Implementation using Class
class Deque:
    def __init__(self):
        self.size = 10
        self.deque = [None] * self.size
        self.front = -1
        self.rear = -1

    def insert_front(self,item):
        if (self.front==0 and self.rear==self.size-1) or (self.front==self.rear+1):
            print("Deque Overflow")
        else:
            if self.front==-1:
                self.front=0
                self.rear=0
            elif self.front==0:
                self.front=self.size-1
            else:
                self.front-=1
            self.deque[self.front]=item

    def insert_rear(self,item):
        if (self.front==0 and self.rear==self.size-1) or (self.front==self.rear+1):
            print("Deque Overflow")
        else:
            if self.front==-1:
                self.front=0
                self.rear=0
            elif self.rear==self.size-1:
                self.rear=0
            else:
                self.rear+=1
            self.deque[self.rear]=item

    def delete_front(self):
        if self.front==-1:
            print("Deque Underflow")
        else:
            item = self.deque[self.front]
            if self.front==self.rear:
                self.front=-1
                self.rear=-1
            elif self.front==self.size-1:
                self.front=0
            else:
                self.front+=1
            return item

    def delete_rear(self):
        if self.front==-1:
            print("Deque Underflow")
        else:
            item = self.deque[self.rear]
            if self.front==self.rear:
                self.front=-1
                self.rear=-1
            elif self.rear==0:
                self.rear=self.size-1
            else:
                self.rear-=1
            return item

