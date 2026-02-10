data_list = []


def input_data():
    global data_list
    values = input("Enter data for a 1D array (separated by spaces): ")

    if values.strip() == "":
        print("\nNo data entered.\n")
        return

    split_values = values.split()
    data_list = []

    for item in split_values:
        if item.isdigit():
            data_list.append(int(item))
        else:
            print("\nInvalid input detected. Only numbers allowed.\n")
            data_list = []
            return

    print("\nData has been stored successfully!\n")


def show_summary():
    if not data_list:
        print("No data available. Please input data first.\n")
        return

    total = len(data_list)
    minimum = min(data_list)
    maximum = max(data_list)
    total_sum = sum(data_list)
    average = total_sum / total

    print("\nData Summary:")
    print(f"- Total elements: {total}")
    print(f"- Minimum value: {minimum}")
    print(f"- Maximum value: {maximum}")
    print(f"- Sum of all values: {total_sum}")
    print(f"- Average value: {average:.2f}\n")


def factorial(number):
    if number < 0:
        return None
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


def filter_data():
    if not data_list:
        print("No data available. Please input data first.\n")
        return

    limit = input("Enter a threshold value:\n")

    if not limit.isdigit():
        print("\nInvalid threshold.\n")
        return

    limit = int(limit)
    filtered = list(filter(lambda x: x >= limit, data_list))

    print(f"\nFiltered Data (values >= {limit}):")
    if not filtered:
        print("No values found.\n")
    else:
        for value in filtered:
            print(value, end=", ")
        print("\n")


def sort_data():
    if not data_list:
        print("No data available. Please input data first.\n")
        return

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        data_list.sort()
        print("\nSorted Data in Ascending Order:")
        for value in data_list:
            print(value, end=", ")
        print("\n")

    elif choice == "2":
        sorted_list = sorted(data_list, reverse=True)
        print("\nSorted Data in Descending Order:")
        for value in sorted_list:
            print(value, end=", ")
        print("\n")

    else:
        print("\nInvalid sorting option.\n")


def calculate_stats(*args, **kwargs):
    lowest = min(data_list)
    highest = max(data_list)
    total = sum(data_list)
    average = total / len(data_list)
    return lowest, highest, total, average


def show_stats():
    if not data_list:
        print("No data available. Please input data first.\n")
        return

    low, high, total, avg = calculate_stats()

    print("\nDataset Statistics:")
    print(f"- Minimum value: {low}")
    print(f"- Maximum value: {high}")
    print(f"- Sum of all values: {total}")
    print(f"- Average value: {avg:.2f}\n")


def menu():
    while True:
        print("Welcome to the Data Analyzer and Transformer Program\n")
        print("Main Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")

        choice = input("\nPlease enter your choice: ")

        if choice == "1":
            print("\nStep 1: Input Data\n")
            input_data()

        elif choice == "2":
            print("\nStep 2: Display Data Summary\n")
            show_summary()

        elif choice == "3":
            print("\nStep 3: Calculate Factorial\n")
            num = input("Enter a number to calculate its factorial: ")

            if not num.isdigit():
                print("\nInvalid number.\n")
            else:
                result = factorial(int(num))
                print(f"\nFactorial of {num} is: {result}\n")

        elif choice == "4":
            print("\nStep 4: Filter Data by Threshold\n")
            filter_data()

        elif choice == "5":
            print("\nStep 5: Sort Data\n")
            sort_data()

        elif choice == "6":
            print("\nStep 6: Display Dataset Statistics\n")
            show_stats()

        elif choice == "7":
            print("\nThank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break

        else:
            print("\nInvalid menu choice. Please try again.\n")


menu()
