def count_words(paragraph):
    words = paragraph.lower().split()
    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    return frequency


def main():
    paragraph = input("Enter a paragraph: ")

    result = count_words(paragraph)

    for word, count in result.items():
        print(f"{word} -> {count}")


main()