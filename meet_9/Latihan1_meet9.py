# Muhammad Fadhil As-Syamil
# 2502551
# 1A - Rekayasa Perangkat Lunak

# Deret Fibonacci


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fib(n-2)

num = int(input("Berapa deret Fibonacci? : "))
for i in range(num):
    print(fibonacci(i), end=" ")


print("\n\nVolume Tabung")
r = float(input("Jari-jari: "))
t = float(input("Tinggi: "))
print(f"Volume: {3.14 * r * r * t}")



print("\nStatistik Nilai")
nilai = list(map(int, input("Masukkan nilai (pisah spasi): ").split()))
print(f"Total: {sum(nilai)}")
print(f"Rata-rata: {sum(nilai) / len(nilai)}")