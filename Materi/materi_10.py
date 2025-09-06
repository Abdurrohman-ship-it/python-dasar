# .py (python), .doc(document), .txt(tex)
# cari posisi detail file yang mau dibuka
file_path = r"C:\Users\LOQ\Desktop\Belajar Python\Untitled-1.txt"
file_pesan = open(file_path, "r")
baca_pesan = file_pesan.read()
print(f"isi pesannya: {baca_pesan}")