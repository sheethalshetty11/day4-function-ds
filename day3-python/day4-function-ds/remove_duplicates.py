def remove_duplicates(values):
    unique_list = []

    for item in values:
        if item not in unique_list:
            unique_list.append(item)

    return unique_list


def main():
    values = input("Enter values separated by spaces: ").split()
    result = remove_duplicates(values)

    print("List without duplicates:")
    print(result)


main()