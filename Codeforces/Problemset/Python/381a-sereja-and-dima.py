def main():
    n = int(input())
    cards = list(map(int, input().split()))
    l = sum1 = sum2 = 0
    r = n - 1
    flag = True
    while l <= r:
        if flag and cards[l] < cards[r]:
            sum1 += cards[r]
            r -= 1
            flag = False
        elif flag:
            sum1 += cards[l]
            l += 1
            flag = False
        elif cards[l] < cards[r]:
            sum2 += cards[r]
            r -= 1
            flag = True
        else:
            sum2 += cards[l]
            l += 1
            flag = True
    print(sum1, sum2)


if __name__ == "__main__":
    main()
