# Contoh Higher Order Function sederhana

def apply_operation(numbers, operation):
    hasil = []
    for num in numbers:
        hasil.append(operation(num))  
    return hasil


def kuadrat(x):
    return x * x

def triple(x):
    return x * 3

# Daftar angka
angka = [1, 2, 3, 4, 5]


print("Kuadrat:", apply_operation(angka, kuadrat))

print("Triple:", apply_operation(angka, triple))

print("Tambah 10:", apply_operation(angka, lambda x: x + 10))
