from solver import solve

def main():
    try:
        n = int(input("Podaj n (rozmiar szachownicy): "))
    except ValueError:
        print("n musi być liczbą całkowitą")
        return

    solutions = solve(n)
    print(f"Liczba rozwiązań dla n = {n}: {solutions}")

if __name__ == "__main__":
    main()
