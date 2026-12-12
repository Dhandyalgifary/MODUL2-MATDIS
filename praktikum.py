#ganjil genap
def ganjil_genap(n):
    return "genap" if n % 2 == 0 else "ganjil"

#prima
def prima(n):
    if n <2: return False
    i = 2
    while i*i <= n:
        if n%i ==0: return False
        i += 1
    return True

#fpb
def fpb(a, b):
    while b != 0: a, b = b, a % b
    return a

#kpk
def kpk(a, b):
    return abs(a*b) // fpb(a, b)

#desimal>hex
def desimal_ke_hex(n):
    digit = "0123456789ABCDEF"
    hasil = ""
    while n > 0:
        hasil = digit[n % 16] + hasil
        n //= 16
    return hasil or "0"

#struktur
data = [260306017, 3, 11, 2026, 12, 7, 2008]
print("=" * 50)
print("ANALISIS BILANGAN")
print("=" * 50)

for n in data:
    print(f"\nBilangan : {n}")
    print(f"Status : {ganjil_genap(n)}")
    print(f"Prima : {'Ya' if prima(n) else 'Tidak'}")
    print(f"Hex : {desimal_ke_hex(n)}")

# FPB dan KPK keseluruhan
hasil_fpb = data[0]
hasil_kpk = data[0]
for x in data[1:]:
    hasil_fpb = fpb(hasil_fpb, x)
    hasil_kpk = kpk(hasil_kpk, x)
    
print(f"\nFPB semua bilangan : {hasil_fpb}")
print(f"KPK semua bilangan : {hasil_kpk}")
