def main():
    t = int(input())
    for _ in range(t):
        n, m = map(int, input().split())
        wall = []
        for _ in range(n):
            wall.append(int(input().replace("#", "1").replace(".", "0"), 2))
        wall.sort()
        for i in range(n - 1):
            if (wall[i] & wall[i + 1]) != wall[i]:
                print("NO")
                break
        else:
            print("YES")


if __name__ == "__main__":
    main()
