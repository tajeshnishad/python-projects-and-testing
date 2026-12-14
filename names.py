from name_function import get_formated_name

print("Enter 'q' anytime to quit")
while True:
    first_name = input("\nEnter your first name: ")
    if first_name == 'q':
        break
    second_name = input("Enter your secind name: ")
    if second_name == 'q':
        break

    formatted_name = get_formated_name(first_name,second_name)
    print(f"\tNeatly formated name: {formatted_name}")