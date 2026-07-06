def factorial(n):
    if n == 1:
        result = 1

    else:
        result = n * factorial(n-1)
    return result

def main():
    factorial(3)

if __name__ == "__main()__":
    main()