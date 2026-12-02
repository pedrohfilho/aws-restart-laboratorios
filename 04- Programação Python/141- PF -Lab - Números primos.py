import math


def isPrime(number):
    if number < 2:
        return False
    for divisor in range(2, int(math.sqrt(number)) + 1):
        if number % divisor == 0:
            return False
    return True


primes = []

for number in range(1, 251):
    if isPrime(number):
        primes.append(number)
        print(number)

with open("results.txt", "w") as resultsFile:
    for prime in primes:
        resultsFile.write(str(prime) + "\n")

print("Total de números primos encontrados: " + str(len(primes)))
