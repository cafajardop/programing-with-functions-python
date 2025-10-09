def main():
    fruit_list = ["pear", "banana", "apple", "mango"]
    print(f"original: {fruit_list}")

    fruit_list.reverse()
    print(f"reversed: {fruit_list}")

    fruit_list.append("orange")
    print(f"append orange: {fruit_list}")

    index = fruit_list.index("apple")
    fruit_list.insert(index, "cherry")
    print(f"insert cherry before apple: {fruit_list}")

    fruit_list.remove("banana")
    print(f"remove banana: {fruit_list}")

    popped = fruit_list.pop()
    print(f"popped element: {popped}")
    print(f"after pop: {fruit_list}")

    fruit_list.sort()
    print(f"sorted: {fruit_list}")

    fruit_list.clear()
    print(f"cleared: {fruit_list}")


if __name__ == "__main__":
    main()
