def main():
    t = int(input())
    for _ in range(t):
        s = input()
        if s[-1] == "L":
            n = -1
        else:
            n = 1
            for c in s[::-1]:
                if c == "S":
                    n = n + (n + 1)
                else:
                    n = n + 1
        print(n)
            


if __name__ == "__main__":
    main()
