## This program will sort 6 to 12 numbers using a bubble sort algorithm.
print("This program will sort 6 to 12 numbers using a bubble sort algorithm.")

## Get the number of numbers to sort from the user
num_of_numbers = int(input("Enter the number of numbers you want to sort (between 6 and 12): "))
while num_of_numbers < 6 or num_of_numbers > 12:
    print("Please enter a valid number between 6 and 12.")
    num_of_numbers = int(input("Enter the number of numbers you want to sort (between 6 and 12): "))

## Get the numbers from the user
numbers = []
for i in range(num_of_numbers):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("Original (unsorted) list:" + str(numbers))

passnumber = 0
swapped = True

## Perform bubble sort; swap adjacent elements if they are in the wrong order
while swapped:
    swapped = False
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
            swapped = True
    passnumber += 1
    print(f"Pass: {passnumber} {numbers}")

print("Sorted list:" + str(numbers))
