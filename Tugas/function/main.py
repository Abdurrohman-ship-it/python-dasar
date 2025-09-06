print("materi 8c = function basic")
print(">>>>>>>>>>>>>>>>>>>>>>>>>>")
# buat fungsi dgn 'def' lalu nama fungsinya
def halo_dunia ():
    print("halo_imamulmu'miniin ")
# panggil nama fungsi disertai()


#parameter"nama" untuk mengambil nilai dari luar
def halo_dunia(nama):
    print("halo mas. ", nama)
    print("--------------------")



#yg didalam string itu adalah argumen
halo_dunia(".bilal")    
halo_dunia("imam")    
halo_dunia(".yanto")    
halo_dunia(".supri")    
halo_dunia(".ijjal")


def luas_persegi_panjang(panjang, lebar):
    print("p =", panjang )
    print("L = ", lebar)
    rumus = panjang * lebar
    print("hasil luas persegi panjang =", rumus )

luas_persegi_panjang(10, 3)
luas_persegi_panjang(6, 100)


#exam
print("--------------------------------------")



def tambah(angkapertama, angkakedua):
    return angkapertama + angkakedua

#return buat mgembalikan nilai
print(tambah(5, 10))