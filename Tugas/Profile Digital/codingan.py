nama = input("Masukkan nama Anda: ")
umur = input("Masukkan umur Anda: ")
kelas = input("Masukkan kelas Anda: ")
hobi = input("Masukkan hobi Anda: ")
cita_cita = input("Masukkan cita-cita Anda: ")
belajar_paling_enak_pagi_atau_malam = input("Belajar paling enak pagi atau malam? ")



print ("1. Wibu")
print ("2. Gamer")
print ("3. K-popers")
print ("4. Anak konten")
print ("5. Anak nongki")

tipe = int(input("Masukkan pilihan tipe kamu (1-5): "))
if tipe == 1:
    tambahan = input("Siapa waifu atau husbando kamu? ")
    komentar = "Bisalah cerita-cerita tentang waifu atau husbando kamu"
elif tipe == 2:
    tambahan = input("Game favorit kamu apa, dan role yang kamu mainkan apa? ")
    komentar = "inpo mabar!"
elif tipe == 3:
    tambahan = input("Siapa bias kamu? ")
    komentar = "k-popers? gg"
elif tipe == 4:
    tambahan = input("Platform favorit kamu? TikTok? YouTube? ")
    komentar = "fb yo"
elif tipe == 5:
    tambahan = input("Nongkrong paling sering di mana? ")
    komentar = "makbar boleh ni, tapi jangan lupa traktirin ya😷"


print("\nJawab pertanyaan bonus ini 🤭:")
print("Teman sebelah kamu bau? (ya/tidak) ")
kocak = input ("Jawaban kamu:")
ayo = "Temen sebelah bau ya? Aduh... kasih pewangi darurat dong, darurat nasional ini 😷"

print("\n=== PROFIL DIGITAL KAMU ===")
print("Nama     :", nama)
print("Umur     :", umur)
print("Kelas    :", kelas)
print("Hobi     :", hobi)
print("Cita-cita:", cita_cita)
print("Belajar Paling Enak Pagi atau Malam :", belajar_paling_enak_pagi_atau_malam)
print("Tahun Lahir:", tahun_lahir := 2025 - int(umur))

# Setelah user memilih tipe, tambahkan pertanyaan tambahan sesuai pilihan


print("\n=== Jawaban Tambahan Kamu ===")
print(ayo)



print("kata2 hari ini, Rindu masa lalu boleh, tapi jangan sampai tertinggal di dalamnya")
print(f"syukron {nama}! Jazakumullah Khairan\n")