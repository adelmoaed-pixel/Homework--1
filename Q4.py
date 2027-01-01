A = float(input("Enter A: "))
B = float(input("Enter B: "))
C = float(input("Enter C: "))

Largest = A

if B > Largest:
    Largest = B

if C > Largest:
    Largest = C

print(Largest)