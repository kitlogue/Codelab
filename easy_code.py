def add(a, b):
    return a + b


def main():
    numbers = [1, 2, 3, 4, 5]
    total = 0
    for n in numbers:
        total = add(total, n)

    print("Numbers:", numbers)
    print("Sum:", total)


if __name__ == "__main__":
    main()
