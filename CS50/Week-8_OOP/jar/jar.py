class Jar:
    def __init__(self, capacity=12):
        if type(capacity) is int and capacity > 0:
            self._capacity = capacity
        else:
            raise ValueError("Not a non-negative int")
        self._size = 0

    def __str__(self):
        return "🍪"*self._size

    def deposit(self, n):
        if type(n) is not int or n < 0:
            raise ValueError("Only positive integer numbers")
        
        if self._size + n > self.capacity:
            raise ValueError("Not space for those cookies")
        
        self._size += n

    def withdraw(self, n):
        if type(n) is not int or n < 0:
            raise ValueError("Only positive integer numbers")
        
        if self._size - n < 0:
            raise ValueError("Not enough cookies")
        
        self._size -= n


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size