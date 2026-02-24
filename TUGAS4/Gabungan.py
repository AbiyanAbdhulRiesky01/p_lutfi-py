import math

# ================== HISTORY ==================
history = []  # list untuk menyimpan riwayat (max 10)
MAX_HISTORY = 10

def add_history(entry):
    history.append(entry)
    if len(history) > MAX_HISTORY:
        history.pop(0)

def show_history():
    if not history:
        print("\nRiwayat kosong.")
    else:
        print("\n--- Riwayat Perhitungan (10 terakhir) ---")
        for i, entry in enumerate(history, 1):
            print(f"{i}. {entry}")

def export_history():
    if not history:
        print("Tidak ada riwayat untuk diekspor.")
        return
    try:
        filename = input("Nama file (misal: history.txt): ").strip()
        if not filename:
            filename = "history.txt"
        with open(filename, 'w') as f:
            for entry in history:
                f.write(entry + "\n")
        print(f"Riwayat berhasil diekspor ke {filename}")
    except Exception as e:
        print(f"Gagal mengekspor: {e}")

# ================== KALKULATOR ARITMATIKA ==================
# (ambil dari kode sebelumnya, sesuaikan agar mencatat history)
def tambah(a, b): return a + b
def kurang(a, b): return a - b
def kali(a, b): return a * b
def bagi(a, b):
    if b == 0: raise ValueError("Pembagian dengan nol!")
    return a / b
def pangkat(a, b): return a ** b
def modulo(a, b):
    if b == 0: raise ValueError("Modulo dengan nol!")
    return a % b
def akar(a):
    if a < 0: raise ValueError("Akar dari bilangan negatif!")
    return math.sqrt(a)

def sin(x): return math.sin(x)
def cos(x): return math.cos(x)
def tan(x): return math.tan(x)
def log10(x): return math.log10(x)
def ln(x): return math.log(x)

def apply_op(a, op, b):
    if op == '+': return tambah(a, b)
    if op == '-': return kurang(a, b)
    if op == '*': return kali(a, b)
    if op == '/': return bagi(a, b)
    if op == '^': return pangkat(a, b)
    if op == '%': return modulo(a, b)
    raise ValueError("Operator tidak dikenal")

def tokenize(expr):
    tokens = []
    i = 0
    expr = expr.replace(' ', '')
    while i < len(expr):
        if expr[i].isdigit() or expr[i] == '.':
            j = i
            while j < len(expr) and (expr[j].isdigit() or expr[j] == '.'):
                j += 1
            tokens.append(float(expr[i:j]))
            i = j
        elif expr[i] in '+-*/%^':
            tokens.append(expr[i])
            i += 1
        else:
            raise ValueError(f"Karakter tidak dikenal: {expr[i]}")
    return tokens

def eval_high(tokens):
    # Pangkat dari kanan
    i = len(tokens) - 1
    while i >= 0:
        if tokens[i] == '^':
            a, b = tokens[i-1], tokens[i+1]
            res = pangkat(a, b)
            tokens = tokens[:i-1] + [res] + tokens[i+2:]
            i = len(tokens) - 1
        else:
            i -= 1
    # Kali, bagi, modulo dari kiri
    i = 0
    while i < len(tokens):
        if tokens[i] in ('*', '/', '%'):
            a, b = tokens[i-1], tokens[i+1]
            if tokens[i] == '*': res = kali(a, b)
            elif tokens[i] == '/': res = bagi(a, b)
            else: res = modulo(a, b)
            tokens = tokens[:i-1] + [res] + tokens[i+2:]
            i = 0
        else:
            i += 1
    return tokens

def eval_low(tokens):
    i = 0
    while i < len(tokens):
        if tokens[i] in ('+', '-'):
            a, b = tokens[i-1], tokens[i+1]
            if tokens[i] == '+': res = tambah(a, b)
            else: res = kurang(a, b)
            tokens = tokens[:i-1] + [res] + tokens[i+2:]
            i = 0
        else:
            i += 1
    return tokens[0]

def evaluate(expr):
    tokens = tokenize(expr)
    tokens_high = eval_high(tokens[:])
    step_str = ' '.join(str(t) for t in tokens_high)
    hasil = eval_low(tokens_high)
    return hasil, step_str

def menu_aritmatika():
    print("\n--- KALKULATOR ARITMATIKA ---")
    while True:
        print("\n1. Operasi Dasar\n2. Operasi Ilmiah\n3. Ekspresi Berantai\n4. Kembali ke Menu Utama")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            print("Operator: +, -, *, /, ^, %, √")
            op = input("Operator: ").strip()
            try:
                if op == '√':
                    a = float(input("Angka: "))
                    res = akar(a)
                    print(f"Hasil: {res}")
                    add_history(f"Akar: √{a} = {res}")
                else:
                    a = float(input("Angka pertama: "))
                    b = float(input("Angka kedua: "))
                    res = apply_op(a, op, b)
                    print(f"Hasil: {res}")
                    add_history(f"Aritmatika: {a} {op} {b} = {res}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '2':
            print("Fungsi: sin, cos, tan, log, ln")
            f = input("Fungsi: ").strip().lower()
            try:
                x = float(input("Nilai (radian untuk trig): "))
                if f == 'sin': res = sin(x); add_history(f"sin({x}) = {res}")
                elif f == 'cos': res = cos(x); add_history(f"cos({x}) = {res}")
                elif f == 'tan': res = tan(x); add_history(f"tan({x}) = {res}")
                elif f == 'log': res = log10(x); add_history(f"log({x}) = {res}")
                elif f == 'ln': res = ln(x); add_history(f"ln({x}) = {res}")
                else: raise ValueError("Fungsi tidak dikenal")
                print(f"Hasil: {res}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '3':
            expr = input("Masukkan ekspresi: ").strip()
            try:
                hasil, langkah = evaluate(expr)
                print(f"Hasil: {hasil}")
                print(f"Langkah: {langkah} = {hasil}")
                add_history(f"Ekspresi: {expr} = {hasil}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '4':
            break
        else:
            print("Pilihan tidak valid")

# ================== KALKULATOR SUHU ==================
def c_to_f(c): return c * 9/5 + 32
def c_to_k(c): return c + 273.15
def c_to_r(c): return c * 4/5
def f_to_c(f): return (f - 32) * 5/9
def k_to_c(k): return k - 273.15
def r_to_c(r): return r * 5/4

to_c = {'C': lambda x: x, 'F': f_to_c, 'K': k_to_c, 'R': r_to_c}
from_c = {'C': lambda x: x, 'F': c_to_f, 'K': c_to_k, 'R': c_to_r}
skala_nama = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin', 'R': 'Reaumur'}

def konversi_suhu(nilai, dari, ke):
    c = to_c[dari](nilai)
    return from_c[ke](c)

def klasifikasi_suhu(c):
    if c <= 0: return "Beku"
    if c <= 15: return "Dingin"
    if c <= 25: return "Normal"
    if c <= 35: return "Panas"
    return "Sangat Panas"

def menu_suhu():
    print("\n--- KALKULATOR SUHU ---")
    while True:
        print("\n1. Konversi Satuan\n2. Tabel Konversi\n3. Klasifikasi Suhu\n4. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            print("Skala: C (Celsius), F (Fahrenheit), K (Kelvin), R (Reaumur)")
            dari = input("Dari: ").strip().upper()
            ke = input("Ke: ").strip().upper()
            if dari not in skala_nama or ke not in skala_nama:
                print("Skala tidak valid")
                continue
            try:
                nilai = float(input("Nilai: "))
                hasil = konversi_suhu(nilai, dari, ke)
                c = to_c[dari](nilai)
                print(f"Hasil: {hasil:.2f}°{ke}")
                print(f"Klasifikasi: {klasifikasi_suhu(c)}")
                add_history(f"Suhu: {nilai}°{dari} = {hasil:.2f}°{ke} ({klasifikasi_suhu(c)})")
            except ValueError:
                print("Input tidak valid")
        elif pilih == '2':
            try:
                start = float(input("Mulai (°C): "))
                end = float(input("Sampai (°C): "))
                step = float(input("Step: "))
                print("\nCelsius | Fahrenheit | Kelvin | Reaumur")
                print("-" * 45)
                c = start
                while c <= end + 1e-9:
                    f = c_to_f(c); k = c_to_k(c); r = c_to_r(c)
                    print(f"{c:7.1f} | {f:10.1f} | {k:7.1f} | {r:8.1f}")
                    c += step
            except ValueError:
                print("Input tidak valid")
        elif pilih == '3':
            try:
                nilai = float(input("Masukkan suhu dalam Celsius: "))
                kl = klasifikasi_suhu(nilai)
                print(f"Klasifikasi: {kl}")
                add_history(f"Klasifikasi: {nilai}°C = {kl}")
            except ValueError:
                print("Input tidak valid")
        elif pilih == '4':
            break
        else:
            print("Pilihan tidak valid")

# ================== KALKULATOR BILANGAN ==================
def to_decimal(angka, basis):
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

def from_decimal(desimal, basis):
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
    return angka, langkah[::-1]

def konversi_bilangan(angka, dari, ke):
    desimal = to_decimal(angka, dari)
    hasil, langkah = from_decimal(desimal, ke)
    return hasil, langkah, desimal

def tambah_basis(angka1, angka2, basis):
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
        proses.append(f"Digit ke-{max_len-i}: {a[i]} + {b[i]} + carry {carry} (sebelum) = {total}, digit {digit}, carry baru {carry}")
    if carry:
        hasil_digits.insert(0, carry)
        proses.append(f"Carry akhir: {carry}")
    hasil_str = ''
    for d in hasil_digits:
        if d < 10:
            hasil_str += str(d)
        else:
            hasil_str += chr(ord('A') + d - 10)
    return hasil_str, proses

def kurang_basis(angka1, angka2, basis):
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
        proses.append(f"Digit ke-{max_len-i}: {a[i]} - {borrow} (pinjam) - {b[i]} = {diff}")
    # Asumsi hasil positif
    hasil_str = ''
    for d in hasil_digits:
        if d < 10:
            hasil_str += str(d)
        else:
            hasil_str += chr(ord('A') + d - 10)
    return hasil_str, proses

def menu_bilangan():
    print("\n--- KALKULATOR BILANGAN ---")
    while True:
        print("\n1. Konversi Basis\n2. Operasi Aritmatika Biner/Oktal/Heks\n3. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            print("Basis: 2 (Biner), 8 (Oktal), 10 (Desimal), 16 (Heksadesimal)")
            try:
                dari = int(input("Dari basis: "))
                ke = int(input("Ke basis: "))
                angka = input("Nilai: ").strip()
                hasil, langkah, desimal = konversi_bilangan(angka, dari, ke)
                print("\nLangkah Konversi:")
                for l in langkah:
                    print(l)
                print(f"\nHasil: {hasil}")
                # Verifikasi built-in (opsional)
                if dari == 10 and ke in (2,8,16):
                    builtin = {2: bin, 8: oct, 16: hex}[ke](int(angka))
                    print(f"Verifikasi (built-in): {builtin[2:]}")
                elif dari in (2,8,16) and ke == 10:
                    builtin = int(angka, dari)
                    print(f"Verifikasi (built-in): {builtin}")
                add_history(f"Konversi: {angka} (basis {dari}) = {hasil} (basis {ke})")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '2':
            print("Pilih operasi: 1. Penjumlahan  2. Pengurangan")
            op = input("Pilih (1/2): ").strip()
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
                            raise ValueError(f"Digit {c} tidak valid")
                    else:
                        if ord(c) - ord('A') + 10 >= basis:
                            raise ValueError(f"Digit {c} tidak valid")
                if op == '1':
                    hasil, proses = tambah_basis(angka1, angka2, basis)
                    print("\nProses penjumlahan:")
                    for p in proses:
                        print(p)
                    print(f"Hasil: {hasil}")
                    add_history(f"Penjumlahan basis {basis}: {angka1} + {angka2} = {hasil}")
                elif op == '2':
                    hasil, proses = kurang_basis(angka1, angka2, basis)
                    print("\nProses pengurangan:")
                    for p in proses:
                        print(p)
                    print(f"Hasil: {hasil}")
                    add_history(f"Pengurangan basis {basis}: {angka1} - {angka2} = {hasil}")
                else:
                    print("Operasi tidak valid")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '3':
            break
        else:
            print("Pilihan tidak valid")

# ================== BONUS: KALKULATOR IP ADDRESS ==================
def ip_to_biner(ip):
    # IP format: xxx.xxx.xxx.xxx
    parts = ip.split('.')
    if len(parts) != 4:
        raise ValueError("Format IP tidak valid")
    biner = []
    for p in parts:
        num = int(p)
        if num < 0 or num > 255:
            raise ValueError("Oktet harus 0-255")
        biner.append(format(num, '08b'))
    return '.'.join(biner)

def hitung_subnet(prefix):
    if prefix < 0 or prefix > 32:
        raise ValueError("Prefix harus 0-32")
    # Subnet mask dalam biner: prefix bit 1, sisanya 0
    mask_biner = '1'*prefix + '0'*(32-prefix)
    # Pecah menjadi 4 oktet
    mask_oktet = [mask_biner[i:i+8] for i in range(0,32,8)]
    mask_desimal = [str(int(ok,2)) for ok in mask_oktet]
    return '.'.join(mask_desimal)

def network_address(ip, prefix):
    # IP dalam biner
    ip_bin = ''.join([format(int(x), '08b') for x in ip.split('.')])
    # Ambil prefix bit pertama
    network_bin = ip_bin[:prefix] + '0'*(32-prefix)
    # Pecah
    oktet = [network_bin[i:i+8] for i in range(0,32,8)]
    network = [str(int(ok,2)) for ok in oktet]
    return '.'.join(network)

def broadcast_address(ip, prefix):
    ip_bin = ''.join([format(int(x), '08b') for x in ip.split('.')])
    broadcast_bin = ip_bin[:prefix] + '1'*(32-prefix)
    oktet = [broadcast_bin[i:i+8] for i in range(0,32,8)]
    broadcast = [str(int(ok,2)) for ok in oktet]
    return '.'.join(broadcast)

def jumlah_host(prefix):
    return 2**(32-prefix) - 2

def menu_ip():
    print("\n--- KALKULATOR IP ADDRESS (BONUS) ---")
    while True:
        print("\n1. Konversi IP ke Biner")
        print("2. Hitung Subnet Mask dari Prefix")
        print("3. Network & Broadcast Address")
        print("4. Kembali")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            ip = input("Masukkan IP (contoh: 192.168.1.1): ").strip()
            try:
                biner = ip_to_biner(ip)
                print(f"Biner: {biner}")
                add_history(f"IP to Biner: {ip} -> {biner}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '2':
            try:
                prefix = int(input("Masukkan prefix (misal 24): "))
                mask = hitung_subnet(prefix)
                print(f"Subnet mask: {mask}")
                add_history(f"Subnet mask /{prefix}: {mask}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '3':
            ip = input("Masukkan IP: ").strip()
            try:
                prefix = int(input("Masukkan prefix: "))
                network = network_address(ip, prefix)
                broadcast = broadcast_address(ip, prefix)
                host = jumlah_host(prefix)
                print(f"Network address: {network}")
                print(f"Broadcast address: {broadcast}")
                print(f"Jumlah host tersedia: {host}")
                add_history(f"IP {ip}/{prefix}: Network {network}, Broadcast {broadcast}, Host {host}")
            except Exception as e:
                print(f"Error: {e}")
        elif pilih == '4':
            break
        else:
            print("Pilihan tidak valid")

# ================== MENU UTAMA ==================
def main():
    while True:
        print("\n" + "="*40)
        print("     SISTEM KALKULATOR MULTI-FUNGSI")
        print("="*40)
        print("  1. Kalkulator Aritmatika")
        print("  2. Kalkulator Suhu")
        print("  3. Kalkulator Konversi Bilangan")
        print("  4. Riwayat Perhitungan")
        print("  5. Export Hasil ke File")
        print("  6. Kalkulator IP Address (Bonus)")
        print("  0. Keluar")
        print("="*40)
        pilih = input("Pilih menu: ").strip()
        if pilih == '1':
            menu_aritmatika()
        elif pilih == '2':
            menu_suhu()
        elif pilih == '3':
            menu_bilangan()
        elif pilih == '4':
            show_history()
        elif pilih == '5':
            export_history()
        elif pilih == '6':
            menu_ip()
        elif pilih == '0':
            print("Terima kasih telah menggunakan kalkulator!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    main()