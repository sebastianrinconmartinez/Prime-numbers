#Is the number a prime?
Number = int(input("Escribe un número: "))
for i in range (2, Number//2 + 1):
    if Number%i == 0:
        print(f"El número {Number} no es primo. Es divisible por {i}")
        break
else:
    print(f"El número {Number} es primo.")