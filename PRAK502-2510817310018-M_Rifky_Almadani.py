def hitung(nilai1, nilai2):
    return abs(nilai1 - nilai2)

def main():
    a, c, b, d = map(int, input().split())

    Hasil = hitung(a, b) + hitung(c, d)
    print(abs(Hasil))
main()