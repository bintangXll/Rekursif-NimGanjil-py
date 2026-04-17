# fungsi rekursif pangkat
def pangkat(a, b):
    if b == 0:
        return 1
    else:
        return a * pangkat(a, b-1)

# fibonacci rekursif
def fib(n):
    if n <= 1:
        return n
    else:
        return fib(n-1) + fib(n-2)

# deret rekursif
def deret(n, i=1):
    if i > n:
        return 0
    else:
        # suku ke-i = F(2i-1) / F(2i) dengan tanda selang-seling
        suku = fib(2*i-1) / fib(2*i)
        if i % 2 == 0:
            suku = -suku
        return suku + deret(n, i+1)


while True:
    print("\nNim Ganjil")
    print("1. A pangkat B")
    print("2. Hitung 1 - 2/3 + 5/8 - 13/21 ...")
    print("0. Keluar")

    pilih = int(input("Masukkan : "))

    if pilih == 1:
        a = int(input("masukan suatu bilangan bulat : "))
        b = int(input("masukan pangkat yang diinginkan : "))

        for i in range(1, b+1):
            print(f"hasil {a} pangkat {i} adalah {pangkat(a,i)}")

    elif pilih == 2:
        n = int(input("Masukkan jumlah N : "))
        hasil = deret(n)
        print(hasil)

    elif pilih == 0:
        break