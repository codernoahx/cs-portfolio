def main():
    t = int(input())
    for _ in range(t):
        n = int(input())
        knights = list(map(int, input().split()))
        if n > 2:
            max_strength = max(knights[0] - 1, knights[n - 1] - 1, max(knights[1:n-1]) - 2)
        else:
            max_strength = max(knights) - 1
        print(max_strength)


if __name__ == "__main__":
    main()
