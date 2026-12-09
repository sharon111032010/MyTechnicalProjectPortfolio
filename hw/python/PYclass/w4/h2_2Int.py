numbers = [23.12, 395.3, 100.4617, 564.329]
#小數格式化output

for i in range(0, len(numbers), 2):
    print(f"|{numbers[i]:>7.2f} {numbers[i+1]:>7.2f}|")

print()

for i in range(0, len(numbers), 2):
    print(f"|{numbers[i]:<7.2f} {numbers[i+1]:<7.2f}|")

