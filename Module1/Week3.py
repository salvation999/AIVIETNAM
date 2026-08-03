import math

class Module:
    def __init__(self):
        self._data = None
    def forward(self):
        raise NotImplementedError("Forward method not implemented.")

class Softmax(Module):
    def __init__(self):
        super().__init__()
    def forward(self, data):
        sum_exp = sum(math.exp(x) for x in data)
        return [math.exp(x) / sum_exp for x in data]
    def __call__(self, data):
        return self.forward(data)

class softmax_stable(Module):
    def __init__(self):
        super().__init__()
    def forward(self, data):
        c = max(data)
        sum_exp = sum(math.exp(x - c) for x in data)
        return [math.exp(x - c) / sum_exp for x in data]
    def __call__(self, data):
        return self.forward(data)

class person():
    def __init__(self, name, yob):
        self.name = name
        self.yob = yob
    def describe(self):
        print(f"Name: {self.name} - YoB: {self.yob}")

class student(person):
    def __init__(self, name, yob, grade):
        super().__init__(name, yob)
        self.grade = grade
    def describe(self):
        print("Student -")
        super().describe()
        print(f" - Grade: {self.grade}")

class teacher(person):
    def __init__(self, name, yob, subject):
        super().__init__(name, yob)
        self.subject = subject
    def describe(self):
        print("Teacher -")
        super().describe()
        print(f" - Subject: {self.subject}")

class doctor(person):
    def __init__(self, name, yob, specialist):
        super().__init__(name, yob)
        self.specialist = specialist
    def describe(self):
        print("Doctor -")
        super().describe()
        print(f" - Specialist: {self.specialist}")

class Ward():
    def __init__(self, name, list_of_persons):
        self.name = name
        self.list_of_persons = list_of_persons
    def add_person(self, person):
        self.list_of_persons.append(person)
    def describe(self):
        print(f"Ward Name: {self.name}\n")
        for people in self.list_of_persons:
            people.describe()
            print("\n")
    def count_doctors(self):
        count = 0
        for people in self.list_of_persons:
            if isinstance(people, doctor):
                count += 1
        return count
    def sort_age(self):
        self.list_of_persons.sort(key=lambda x: x.yob)
    def compute_average(self):
        count = 0
        total_age = 0
        for people in self.list_of_persons:
            if isinstance(people, teacher):
                count += 1
                total_age += people.yob
        if count == 0:
            return 0
        return total_age // count

class Stack():
    def __init__(self, capacity):
        self.items = []
        self.capacity = capacity
    def is_empty(self):
        return len(self.items) == 0
    def is_full(self):
        return len(self.items) == self.capacity
    def pop(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.items.pop()
    def push(self, value):
        if self.is_full():
            raise Exception("Stack is full")
        self.items.append(value)
    def top(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        return self.items[-1]

class Queue():
    def __init__(self, capacity):
        self.items = []
        self.capacity = capacity
    def is_empty(self):
        return len(self.items) == 0
    def is_full(self):
        return len(self.items) == self.capacity
    def dequeue(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items.pop(0)
    def enqueue(self, value):
        if self.is_full():
            raise Exception("Queue is full")
        self.items.append(value)
    def front(self):
        if self.is_empty():
            raise Exception("Queue is empty")
        return self.items[0]