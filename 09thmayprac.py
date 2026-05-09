'''existing_balance = 1000.0
withdrawal_amount = float(input("Enter the amount to withdraw: "))

if withdrawal_amount > existing_balance:
    print("Insufficient funds. Withdrawal denied.")
else:
    existing_balance -= withdrawal_amount
    print("Withdrawal successful. Remaining balance:", existing_balance)'''

'''username = 'aditya2529'
password = 'aditya@2529'
input_username = input("Enter your username: ")
input_password = input("Enter your password: ")        
if input_username == username and input_password == password:
    print("Login successful!")
else:
    print("Login failed. Invalid username or password.")'''

'''marks = int(input("Enter your marks: "))
family_income = float(input("Enter your family income: "))
if marks >= 90 and family_income < 50000:
    print("You are eligible for a scholarship.")
else:
    print("You are not eligible for a scholarship.")'''

'''i = 1

while i <= 100: 
    print(i) 
    i += 1'''

'''i = 1
while i <= 100:
    if i % 2 == 0:
        print(i)
    i += 1'''

'''multiplication_table = int(input("Enter a number to generate its multiplication table: "))

for i in range(1, 11):
    print(multiplication_table, "x", i, "=", multiplication_table * i)'''


'''i = 1
y = 0

while i <= 10:  
    y = y + i
    i += 1

print("The sum of the first 10 natural numbers is:", y)'''

'''i = 1

for i in range(1, 11):
    if i % 2 != 0:
        print("The odd numbers from 1 to 10 are:", i)'''

'''text = "Hello, World!"
print(text.upper())
print(text.lower())
print(len(text))
reversed_text = text[::-1]
print(reversed_text)
vowel_count = sum(1 for char in text if char.lower() in 'aeiou')
print("Number of vowels in the text:", vowel_count)
palindrome_check = text.replace(" ", "").lower() == text.replace(" ", "").lower()[::-1]
print("Is the text a palindrome?", palindrome_check)
replaced_text = text.replace("World", "Python")
print("Text after replacement:", replaced_text)'''

'''numbers = [1, 2, 3, 4, 5]
appended_numbers = numbers + [6, 7, 8, 9, 10]
print("Appended List:", appended_numbers)
numbers.append(6)
numbers.append(7)   
numbers.append(8)
print("List after appending:", numbers)
numbers.remove(2)
print("List after removing 2:", numbers)
largest_number = max(numbers)
print("Largest number in the list:", largest_number)
sum_of_numbers = sum(numbers)
print("Sum of numbers in the list:", sum_of_numbers)'''

'''colors = ("red", "green", "blue", "yellow", "orange")
print("Colors in the tuple:", colors)
print(colors[0])'''

'''cities = ("New York", "London", "Paris", "Tokyo", "Sydney")
print("Cities in the tuple:", cities)
print(cities[1])
print(cities.count)'''

student = {"name": "aditya", "age": 42, "salary": 35.5, "is_married": True}
print("Name:", student["name"])

employee_directory = {
    "E001": {"name": "Alice", "age": 30, "department": "HR"},
    "E002": {"name": "Bob", "age": 25, "department": "IT"},
    "E003": {"name": "Charlie", "age": 28, "department": "Finance"}
}
employee_directory["E004"] = {"name": "David", "age": 35, "department": "Marketing"}   
print("Employee Directory:", employee_directory)
employee_directory.update({"E002": {"name": "Bob", "age": 26, "department": "IT"}})
print("Updated Employee Directory:", employee_directory)


