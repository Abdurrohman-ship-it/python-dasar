kataKu = "coding"
for huruf in kataKu:
    print(huruf)

jumlah_rentang = 5
for item in range(jumlah_rentang):
    print(f"Item ke-{item}")

jawab = 'ya'
hitung = 0
# selama input dari variabel jawab
# diisikan 'ya' maka ulangi terus
while(jawab == 'ya'):
    hitung += 1
    print(f"Perulangan ke-{hitung}")
    jawab = input("Ulangi lagi tidak? (ya/tidak): ")

    