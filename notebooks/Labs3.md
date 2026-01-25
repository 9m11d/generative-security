# Week 3 Labs
## 03.1 LangChain Agents
### Tools
The result of `01_tools_python.py`:

![](../assets/screenshots/Labs3/tools.png)

| Prompt                                                                 | Tool Used        | Args  |
|------------------------------------------------------------------------|------------------|------------------------------------------|
| Create a file named `foo` in the current directory and list the contents in the directory | Python_REPLTool  | ```python
with open('foo', 'w') as f:
    f.write('This is a test file.')
import os
print(os.listdir('.'))
``` |
| Sort the following list: 12, 35, 40, 22, 10, 3. Once the list is sorted identify the third largest number and check if it is prime.  | Python_REPLTool  | ```python
numbers = [12, 35, 40, 22, 10, 3]
numbers.sort()
print(f"Sorted list: {numbers}")
third_largest = numbers[-3]
print(f"Third largest number: {third_largest}")

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(f"Is {third_largest} prime? {is_prime(third_largest)}")
``` |
| Calculate the 10th Fibonacci number                                     | Python_REPLTool  | ```python
def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

print(fibonacci(10))
``` |
