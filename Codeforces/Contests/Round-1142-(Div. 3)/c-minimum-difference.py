def main():
    t = int(input())
    for _ in range(t):
        n, s = map(int, input().split())
        if s < (n * (n + 1) // 2):
            print(-1)
        else:
            left = s - (n * (n + 1) // 2)
            for i in range(n, 0, -1):
                ans = i + (left // n)
                if left % n != 0:
                    left -= 1
                    ans += 1
                print(ans)


if __name__ == "__main__":
    main()
