# Fungsi konversi dasar
def c_to_f(c): return c * 9/5 + 32
def c_to_k(c): return c + 273.15
def c_to_r(c): return c * 4/5
def f_to_c(f): return (f - 32) * 5/9
def k_to_c(k): return k - 273.15
def r_to_c(r): return r * 5/4

# Kamus konversi ke dan dari Celsius
to_c = {'C': lambda x: x, 'F': f_to_c, 'K': k_to_c, 'R': r_to_c}
from_c = {'C': lambda x: x, 'F': c_to_f, 'K': c_to_k, 'R': c_to_r}

def konversi(nilai, dari, ke):
    """Konversi antar skala suhu"""
    c = to_c[dari](nilai)
    return from_c[ke](c)

def klasifikasi(c):
    """Klasifikasi suhu berdasarkan Celsius"""
    if c <= 0: return "Beku"
    if c <= 15: return "Dingin"
    if c <= 25: return "Normal"
    if c <= 35: return "Panas"
    return "Sangat Panas"

def main():
    skala = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin', 'R': 'Reaumur'}
    while True:
        print("\n=== KALKULATOR SUHU ===")
        print("1. Konversi Satuan")
        print("2. Tabel Konversi")
        print("3. Klasifikasi Suhu")
        print("4. Keluar")
        pilih = input("Pilih: ").strip()
        
        if pilih == '1':
            print("Skala: C (Celsius), F (Fahrenheit), K (Kelvin), R (Reaumur)")
            dari = input("Dari: ").strip().upper()
            ke = input("Ke: ").strip().upper()
            if dari not in skala or ke not in skala:
                print("Skala tidak valid")
                continue
            try:
                nilai = float(input("Nilai: "))
                hasil = konversi(nilai, dari, ke)
                c = to_c[dari](nilai)  # suhu dalam Celsius untuk klasifikasi
                print(f"Hasil: {hasil:.1f}°{ke}")
                print(f"Klasifikasi: {klasifikasi(c)}")
            except ValueError:
                print("Input tidak valid")
        
        elif pilih == '2':
            print("Tabel konversi dari Celsius ke semua skala")
            try:
                start = float(input("Mulai (°C): "))
                end = float(input("Sampai (°C): "))
                step = float(input("Step: "))
                print("\nCelsius | Fahrenheit | Kelvin | Reaumur")
                print("-" * 45)
                c = start
                while c <= end + 1e-9:  # toleransi floating point
                    f = c_to_f(c)
                    k = c_to_k(c)
                    r = c_to_r(c)
                    print(f"{c:7.1f} | {f:10.1f} | {k:7.1f} | {r:8.1f}")
                    c += step
            except ValueError:
                print("Input tidak valid")
        
        elif pilih == '3':
            try:
                nilai = float(input("Masukkan suhu dalam Celsius: "))
                print(f"Klasifikasi: {klasifikasi(nilai)}")
            except ValueError:
                print("Input tidak valid")
        
        elif pilih == '4':
            break
        else:
            print("Pilihan tidak valid")

if __name__ == "__main__":
    main()