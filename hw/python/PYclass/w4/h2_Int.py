numbers = [85, 4, 299, 478]

for i in range(0, len(numbers), 2):
    print(f"|{numbers[i]:>5} {numbers[i+1]:>5}|")

print()

for i in range(0, len(numbers), 2):
    print(f"|{numbers[i]:<5} {numbers[i+1]:<5}|")

