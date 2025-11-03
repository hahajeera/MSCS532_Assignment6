import random

# -------------------------------
# PART 1: SELECTION ALGORITHMS
# -------------------------------

# --- Randomized Quickselect ---
def randomized_partition(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quickselect(arr, low, high, k):
    if low == high:
        return arr[low]
    pi = randomized_partition(arr, low, high)
    if k == pi:
        return arr[pi]
    elif k < pi:
        return quickselect(arr, low, pi - 1, k)
    else:
        return quickselect(arr, pi + 1, high, k)

# --- Deterministic Median of Medians ---
def select(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]
    
    sublists = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(sublist)[len(sublist)//2] for sublist in sublists]
    pivot = select(medians, len(medians)//2)
    
    lows = [el for el in arr if el < pivot]
    highs = [el for el in arr if el > pivot]
    pivots = [el for el in arr if el == pivot]
    
    if k < len(lows):
        return select(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return select(highs, k - len(lows) - len(pivots))

# --- Test Selection Algorithms ---
print("=== PART 1: SELECTION ALGORITHMS ===")
arrays = {
    "Random": [7, 2, 5, 3, 9, 1, 8],
    "Sorted": [1, 2, 3, 4, 5, 6, 7],
    "Reverse Sorted": [7, 6, 5, 4, 3, 2, 1]
}
k_values = [1, 3, 5]

for name, arr in arrays.items():
    print(f"\nArray type: {name}")
    for k in k_values:
        print(f"{k}-th smallest (Randomized Quickselect): {quickselect(arr.copy(), 0, len(arr)-1, k-1)}")
        print(f"{k}-th smallest (Deterministic Median of Medians): {select(arr.copy(), k-1)}")

# -------------------------------
# PART 2: DATA STRUCTURES
# -------------------------------

print("\n=== PART 2: DATA STRUCTURES ===")

# --- Stack ---
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop() if self.items else None
    def peek(self):
        return self.items[-1] if self.items else None
    def is_empty(self):
        return len(self.items) == 0

print("\n--- Stack ---")
stack = Stack()
stack.push(10)
stack.push(20)
stack.push(30)
print("Pop:", stack.pop())
print("Peek:", stack.peek())
print("Is empty:", stack.is_empty())

# --- Queue ---
class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        return self.items.pop(0) if self.items else None
    def is_empty(self):
        return len(self.items) == 0
    def peek(self):
        return self.items[0] if self.items else None

print("\n--- Queue ---")
queue = Queue()
queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
print("Dequeue:", queue.dequeue())
print("Peek:", queue.peek())
print("Is empty:", queue.is_empty())

# --- Singly Linked List ---
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def delete(self, data):
        current = self.head
        prev = None
        while current:
            if current.data == data:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False
    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

print("\n--- Linked List ---")
ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
print("Initial List:")
ll.display()
ll.delete(20)
print("After deleting 20:")
ll.display()
