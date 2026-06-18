import random
numbers = [random.randint(1, 100) for i in range(10)]
print("Original List:", numbers)
print("Ascending Order:", sorted(numbers))
print("Descending Order:", sorted(numbers, reverse=True))
print("Minimum Value:", min(numbers))
print("Maximum Value:", max(numbers))
average = sum(numbers) / len(numbers)
print("Average:", average)