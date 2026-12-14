from names_function import get_formated_name
print("Enter 'q' at any time to quit")

while True:
    first = input("\nEnter your first name: ").strip()
    if first == 'q':
        break
    second = input("Enter your second name: ").strip()
    if second == 'q':
        break

    formatted_name = get_formated_name(first,second)
    print(f"\tFormatted name: {formatted_name}")