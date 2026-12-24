def main():
    t = int(input())
    for _ in range(t):
        a, d, l, r, k = map(int, input().split())
        if a < l or a > r:
            k -= 1
        while k > 0:
            if l <= a + d <= r or l <= a <= r:
                a = r + 1
            else:
                a += d
            k -= 1
        print(a)
        

if __name__ == "__main__":
    main()
