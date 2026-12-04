n = int(input("Ingrese un número: "))

if n < 2:
    print(f"{n} no es primo")
elif n == 2:
    print(f"{n} es primo")
else:
    es_primo = True
    divisor = 2

    while divisor < n and es_primo:
        if n % divisor == 0:
            es_primo = False
        divisor = divisor + 1

    if es_primo:
        print(f"{n} es primo")
    else:
        print(f"{n} no es primo")
