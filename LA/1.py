"""QNO 1:(3+3)
======
Develop a *menu-driven Python application* that performs different String and List operations.

The application must be designed using *Packages and Modules*. The business logic for
 each operation should be written in separate modules, while main.py should be responsible for displaying the menu,
accepting user input, and calling the appropriate functions.

---

==>Required Project Structure

Assessment/
│
├── main.py
│
├── string_operations/
│   ├── _init_.py
│   └── substring.py
│
└── list_operations/
    ├── _init_.py
    └── subarray.py


---

=> Menu

The application should continuously display the following menu:

========== MENU ==========

1. Print All Substrings
2. Minimum Size Subarray Sum
3. Exit

Enter your choice:

## Option 1 – Print All Substrings

Ask the user to enter a string.

Create a function inside:

text
string_operations/substring.py


The function should print all possible substrings of the given string.

=>Sample Input

Enter your choice: 1

Enter a string: ABC

Expected Output

All substrings are:

A
AB
ABC
B
BC
C

Option 2 – Minimum Size Subarray Sum

Ask the user to enter the number of elements, list elements, and target value.

Create a function inside:

list_operations/subarray.py

The function should find the **minimum length of a contiguous subarray** whose sum is greater than or equal to the given target.

If no such subarray exists, return `0`.

==> Sample Input

Enter your choice: 2

Enter number of elements: 6

Enter elements:
2
3
1
2
4
3

Enter target: 7

=>Expected Output

List: [2, 3, 1, 2, 4, 3]
Target: 7

Minimum size subarray: 2

Explanation:

[4, 3] → Sum = 7
Length = 2


 Option 3 – Exit

When the user selects `3`, display:

Thank you for using the application.

and terminate the program.

---

# Important Requirements

1. The application must be **menu-driven**.
2. The menu should continue displaying until the user selects **Exit**.
3. Use separate **packages and modules** as specified.
4. Do not write the complete business logic inside `main.py`.
5. Create separate functions for both operations.
6. Take all required data from the user.
7. Use proper function calling and module importing.
8. For Option 2, consider only **positive integers**.
9. Do not use external libraries to directly solve either problem.
10. Handle an invalid menu choice appropriately.

### Invalid Choice Example

Enter your choice: 5

Invalid choice. Please enter a valid choice.

## Complete Application Flow

text
========== MENU ==========

1. Print All Substrings
2. Minimum Size Subarray Sum
3. Exit

Enter your choice: 1

Enter a string: ABC

All substrings are:

A
AB
ABC
B
BC
C


========== MENU ==========

1. Print All Substrings
2. Minimum Size Subarray Sum
3. Exit

Enter your choice: 2

Enter number of elements: 6
Enter elements:
2
3
1
2
4
3

Enter target: 7

Minimum size subarray: 2


========== MENU ==========

1. Print All Substrings
2. Minimum Size Subarray Sum
3. Exit

Enter your choice: 3

Thank you for using the application."""

"""print("========== MENU ==========")
print("1. Print All Substrings")
print("2. Minimum Size Subarray Sum")
print("3. Exit")

choice=int(input("enter the choice:"))
match(choice):
  case 1:
        result=""
        string=input("enter string:")
        for i in range(0,len(string)):
                if string[i] not in result:
                     
                     result+=(string[i])
                     result1=""
                     for j in range(i+1,len(string)):
                          if string[j] not in result:
                               result1+=(string[i])
                          print(result1)
                        
                print(result)
  case 2:
          list=[]
          n=int(input("enter the number of element:"))
          for i in range(0,n):
                m=int(input("enter the elements:"))
                list.append(m)
          print(list)
          final=[]
          min=len(list)
          tar=int(input("enter the target:"))
          for i in range(0,len(list)):
                for j in range(i+1,len(list)):
                      if list[i]+list[j]==tar:
                            if len(final)<min:
                              final.append(list(i)+list(j))
                      print(final)"""
def print_all_substrings(value):
    """Print every non-empty substring of a string."""
    for start in range(len(value)):
        for end in range(start + 1, len(value) + 1):
            print(value[start:end])


def minimum_subarray_length(numbers, target):
    """Return the shortest contiguous subarray length with sum >= target."""
    left = 0
    window_sum = 0
    minimum_length = len(numbers) + 1

    for right, number in enumerate(numbers):
        window_sum += number

        while window_sum >= target:
            minimum_length = min(minimum_length, right - left + 1)
            window_sum -= numbers[left]
            left += 1

    return 0 if minimum_length > len(numbers) else minimum_length


def read_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positive integer.")
        except ValueError:
            print("Please enter a valid integer.")


def main():
    while True:
        print("\n========== MENU ==========")
        print("1. Print All Substrings")
        print("2. Minimum Size Subarray Sum")
        print("3. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            value = input("\nEnter a string: ")
            print("\nAll substrings are:")
            print_all_substrings(value)

        elif choice == "2":
            count = read_positive_integer("\nEnter number of elements: ")
            numbers = []

            print("Enter elements:")
            for index in range(count):
                number = read_positive_integer(f"Element {index + 1}: ")
                numbers.append(number)

            target = read_positive_integer("Enter target: ")
            result = minimum_subarray_length(numbers, target)

            print(f"\nList: {numbers}")
            print(f"Target: {target}")
            print(f"\nMinimum size subarray: {result}")

        elif choice == "3":
            print("\nThank you for using the application.")
            break

        else:
            print("\nInvalid choice. Please enter a valid choice.")


if __name__ == "__main__":
    main()
                        


          




        


