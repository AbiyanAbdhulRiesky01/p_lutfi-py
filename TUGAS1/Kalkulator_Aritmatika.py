import math

# Operasi dasar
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

# Operasi ilmiah
def sin(x): return math.sin(x)
def cos(x): return math.cos(x)
def tan(x): return math.tan(x)
def log10(x): return math.log10(x)
def ln(x): return math.log(x)

# Terapkan operator
def apply_op(a, op, b):
    if op == '+': return tambah(a, b)
    if op == '-': return kurang(a, b)
    if op == '*': return kali(a, b)
    if op == '/': return bagi(a, b)
    if op == '^': return pangkat(a, b)
    if op == '%': return modulo(a, b)
    raise ValueError("Operator tidak dikenal")

# Tokenisasi ekspresi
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

# Evaluasi operator precedence tinggi (* / % ^)
def eval_high(tokens):
    # Pangkat (asosiatif kanan) dari kanan
    i = len(tokens) - 1
    while i >= 0:
        if tokens[i] == '^':
            a, b = tokens[i-1], tokens[i+1]
            res = pangkat(a, b)
            tokens = tokens[:i-1] + [res] + tokens[i+2:]
            i = len(tokens) - 1
        else:
            i -= 1
    # Kali, bagi, modulo (asosiatif kiri) dari kiri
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

# Evaluasi operator rendah (+ -)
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

# Evaluasi ekspresi berantai dengan langkah
def evaluate(expr):
    tokens = tokenize(expr)
    tokens_high = eval_high(tokens[:])  # hasil setelah * / % ^
    # Buat string langkah (setelah high)
    step_str = ' '.join(str(t) for t in tokens_high)
    hasil = eval_low(tokens_high)
    return hasil, step_str

# Menu utama
def main():
    while True:
        print("\n=== KALKULATOR ARITMATIKA ===")
        print("1. Operasi Dasar")
        print("2. Operasi Ilmiah")
        print("3. Ekspresi Berantai")
        print("4. Keluar")
        pilih = input("Pilih: ").strip()
        if pilih == '1':
            print("\n--- Operasi Dasar ---")
            print("Operator: +, -, *, /, ^, %, √")
            op = input("Operator: ").strip()
            if op == '√':
                a = float(input("Angka: "))
                try:
                    print("Hasil:", akar(a))
                except ValueError as e:
                    print("Error:", e)
            else:
                a = float(input("Angka pertama: "))
                b = float(input("Angka kedua: "))
                try:
                    print("Hasil:", apply_op(a, op, b))
                except ValueError as e:
                    print("Error:", e)
        elif pilih == '2':
            print("\n--- Operasi Ilmiah ---")
            print("Fungsi: sin, cos, tan, log, ln")
            f = input("Fungsi: ").strip().lower()
            x = float(input("Nilai (radian untuk trig): "))
            try:
                if f == 'sin': res = sin(x)
                elif f == 'cos': res = cos(x)
                elif f == 'tan': res = tan(x)
                elif f == 'log': res = log10(x)
                elif f == 'ln': res = ln(x)
                else: raise ValueError("Fungsi tidak dikenal")
                print("Hasil:", res)
            except ValueError as e:
                print("Error:", e)
        elif pilih == '3':
            print("\n--- Ekspresi Berantai ---")
            expr = input("Masukkan ekspresi: ").strip()
            try:
                hasil, langkah = evaluate(expr)
                print("Hasil:", hasil)
                print("Langkah:", langkah, "=", hasil)
            except Exception as e:
                print("Error:", e)
        elif pilih == '4':
            break
        else:
            print("Pilihan tidak valid")

if __name__ == "__main__":
    main()