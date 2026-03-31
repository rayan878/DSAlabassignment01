# Algorithmic Efficiency & Recursion Toolkit (AERT)

# -----------------------------
# Part A: Stack ADT
# -----------------------------

class StackADT:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


# -----------------------------
# Part B: Factorial (Recursion)
# -----------------------------

def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)


# -----------------------------
# Fibonacci
# -----------------------------

call_count_naive = 0
call_count_memo = 0
memo = {}

def fib_naive(n):
    global call_count_naive
    call_count_naive += 1

    if n <= 1:
        return n

    return fib_naive(n-1) + fib_naive(n-2)


def fib_memo(n):
    global call_count_memo
    call_count_memo += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        return n

    memo[n] = fib_memo(n-1) + fib_memo(n-2)
    return memo[n]


# -----------------------------
# Part C: Tower of Hanoi
# -----------------------------

def hanoi(n, source, auxiliary, destination):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        print(move)
        stack.push(move)
        return

    hanoi(n-1, source, destination, auxiliary)

    move = f"Move disk {n} from {source} to {destination}"
    print(move)
    stack.push(move)

    hanoi(n-1, auxiliary, source, destination)


# -----------------------------
# Part D: Binary Search
# -----------------------------

def binary_search(arr, key, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, key, low, mid-1)

    else:
        return binary_search(arr, key, mid+1, high)


# -----------------------------
# MAIN FUNCTION
# -----------------------------

if __name__ == "__main__":

    print("===== AERT Toolkit =====")

    # Stack
    stack = StackADT()

    print("\n--- Factorial ---")
    for n in [0,1,5,10]:
        print(f"factorial({n}) =", factorial(n))


    print("\n--- Fibonacci ---")

    for n in [5,10,20,30]:

        call_count_naive = 0
        call_count_memo = 0
        memo.clear()

        naive_result = fib_naive(n)
        memo_result = fib_memo(n)

        print(f"\nFibonacci({n})")
        print("Naive Result:", naive_result)
        print("Naive Calls:", call_count_naive)

        print("Memo Result:", memo_result)
        print("Memo Calls:", call_count_memo)


    print("\n--- Tower of Hanoi (N=3) ---")
    hanoi(3,"A","B","C")


    print("\n--- Binary Search ---")

    arr = [1,3,5,7,9,11,13]

    tests = [7,1,13,2]

    for key in tests:
        result = binary_search(arr,key,0,len(arr)-1)
        print(f"Search {key} -> Index:",result)

    empty = []
    print("Search in empty array:", binary_search(empty,5,0,len(empty)-1))