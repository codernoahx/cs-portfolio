def main():
    n = int(input())
    actual = sum(list(map(int, input().split())))
    expected = (n * (n + 1)) // 2
    print(expected - actual)


if __name__ == "__main__":
    main()
