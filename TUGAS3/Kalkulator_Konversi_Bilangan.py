# Fungsi konversi ke desimal (manual)
def to_decimal(angka, basis):
    """Konversi string angka dalam basis tertentu ke desimal"""
    desimal = 0
    angka = angka.upper()
    for digit in angka:
        if digit.isdigit():
            nilai = int(digit)
        else:
            nilai = ord(digit) - ord('A') + 10
        if nilai >= basis:
            raise ValueError(f"Digit {digit} tidak valid untuk basis {basis}")
        desimal = desimal * basis + nilai
    return desimal

# Fungsi konversi dari desimal ke basis lain dengan langkah
def from_decimal(desimal, basis):
    """Konversi desimal ke basis, kembalikan (hasil, langkah)"""
    if desimal == 0:
        return "0", ["0"]
    angka = ""
    sisa = desimal
    langkah = []
    while sisa > 0:
        remainder = sisa % basis
        if remainder < 10:
            digit = str(remainder)
        else:
            digit = chr(ord('A') + remainder - 10)
        langkah.append(f"{sisa} / {basis} = {sisa // basis} sisa {remainder} ↑")
        angka = digit + angka
        sisa //= basis
    return angka, langkah[::-1]  # balik agar langkah sesuai urutan

# Konversi antar basis dengan langkah
def konversi(angka, dari_basis, ke_basis):
    # Ke desimal dulu
    desimal = to_decimal(angka, dari_basis)
    # Dari desimal ke basis tujuan
    hasil, langkah = from_decimal(desimal, ke_basis)
    return hasil, langkah, desimal

# Operasi aritmatika dalam basis tertentu dengan tampilan column-wise
def tambah_basis(angka1, angka2, basis):
    # Ubah ke list digit (dalam integer)
    def str_to_digits(s):
        s = s.upper()
        digits = []
        for c in s:
            if c.isdigit():
                digits.append(int(c))
            else:
                digits.append(ord(c) - ord('A') + 10)
        return digits
    a = str_to_digits(angka1)
    b = str_to_digits(angka2)
    # Panjang maks
    max_len = max(len(a), len(b))
    a = [0]*(max_len - len(a)) + a
    b = [0]*(max_len - len(b)) + b
    carry = 0
    hasil_digits = []
    proses = []
    for i in range(max_len-1, -1, -1):
        total = a[i] + b[i] + carry
        digit = total % basis
        carry = total // basis
        hasil_digits.insert(0, digit)
        proses.append(f"Digit ke-{max_len-i}: {a[i]} + {b[i]} + carry {carry_old if i!=max_len-1 else 0} = {total}, digit {digit}, carry baru {carry}")
        # Simpan carry lama untuk ditampilkan? Kita perlu sedikit modifikasi
    if carry:
        hasil_digits.insert(0, carry)
        proses.append(f"Carry akhir: {carry}")
    # Ubah hasil ke string
    hasil_str = ''
    for d in hasil_digits:
        if d < 10:
            hasil_str += str(d)
        else:
            hasil_str += chr(ord('A') + d - 10)
    return hasil_str, proses

def kurang_basis(angka1, angka2, basis):
    # Pastikan angka1 >= angka2? Kita asumsikan positif
    def str_to_digits(s):
        s = s.upper()
        digits = []
        for c in s:
            if c.isdigit():
                digits.append(int(c))
            else:
                digits.append(ord(c) - ord('A') + 10)
        return digits
    a = str_to_digits(angka1)
    b = str_to_digits(angka2)
    # Panjang sama, tambah leading zero
    max_len = max(len(a), len(b))
    a = [0]*(max_len - len(a)) + a
    b = [0]*(max_len - len(b)) + b
    borrow = 0
    hasil_digits = []
    proses = []
    for i in range(max_len-1, -1, -1):
        diff = a[i] - borrow - b[i]
        if diff < 0:
            diff += basis
            borrow = 1
        else:
            borrow = 0
        hasil_digits.insert(0, diff)
        proses.append(f"Digit ke-{max_len-i}: {a[i]} - {borrow_old} - {b[i]} = {diff} (pinjam {borrow})")
    # Jika masih borrow, berarti negatif (tidak ditangani)
    hasil_str = ''
    for d in hasil_digits:
        if d < 10:
            hasil_str += str(d)
        else:
            hasil_str += chr(ord('A') + d - 10)
    return hasil_str, proses

# Menu utama
def main():
    basis_nama = {2: "Biner", 8: "Oktal", 10: "Desimal", 16: "Heksadesimal"}
    while True:
        print("\n=== KALKULATOR BILANGAN ===")
        print("1. Konversi Basis")
        print("2. Operasi Aritmatika Biner/Oktal/Heks")
        print("3. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            print("Basis: 2 (Biner), 8 (Oktal), 10 (Desimal), 16 (Heksadesimal)")
            try:
                dari = int(input("Dari basis: "))
                ke = int(input("Ke basis: "))
                angka = input("Nilai: ").strip()
                # Validasi input sesuai basis
                # Lakukan konversi
                hasil, langkah, desimal = konversi(angka, dari, ke)
                print("\nLangkah Konversi:")
                for l in langkah:
                    print(l)
                print(f"\nHasil: {hasil}")
                # Verifikasi dengan built-in jika basis 2,8,16
                if dari == 10 and ke in (2,8,16):
                    builtin = {2: bin, 8: oct, 16: hex}[ke](int(angka))
                    print(f"Verifikasi (built-in): {builtin[2:]}")
                elif dari in (2,8,16) and ke == 10:
                    builtin = int(angka, dari)
                    print(f"Verifikasi (built-in): {builtin}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '2':
            print("Pilih operasi:")
            print("1. Penjumlahan")
            print("2. Pengurangan")
            op = input("Pilih operasi (1/2): ").strip()
            print("Basis: 2 (Biner), 8 (Oktal), 16 (Heksadesimal)")
            try:
                basis = int(input("Masukkan basis: "))
                if basis not in (2,8,16):
                    print("Basis harus 2, 8, atau 16")
                    continue
                angka1 = input("Angka pertama: ").strip().upper()
                angka2 = input("Angka kedua: ").strip().upper()
                # Validasi digit
                for c in angka1+angka2:
                    if c.isdigit():
                        if int(c) >= basis:
                            raise ValueError(f"Digit {c} tidak valid untuk basis {basis}")
                    else:
                        if ord(c) - ord('A') + 10 >= basis:
                            raise ValueError(f"Digit {c} tidak valid untuk basis {basis}")
                if op == '1':
                    hasil, proses = tambah_basis(angka1, angka2, basis)
                    print("\nProses penjumlahan column-wise:")
                    for p in proses:
                        print(p)
                    print(f"Hasil: {hasil}")
                elif op == '2':
                    hasil, proses = kurang_basis(angka1, angka2, basis)
                    print("\nProses pengurangan column-wise:")
                    for p in proses:
                        print(p)
                    print(f"Hasil: {hasil}")
                else:
                    print("Operasi tidak valid")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '3':
            break
        else:
            print("Pilihan tidak valid")

if __name__ == "__main__":
    main()