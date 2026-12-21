def main():
    n = int(input())
    while n != 1:
        print(n)
        if n % 2 == 0:
            n //= 2
        else:
            n *= 3
            n += 1
    print(n)

if __name__ == "__main__":
    main()
