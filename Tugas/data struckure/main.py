print("materi 7c - python data structure")
print("---------------------------------")
# set -> { } -> tidak berurutan, berubah, tidak duplikat
game_ridho = {"genshin", "mlbb", "delta force"}
game_imam = {"valorant", "point blank", "genshin"}
# .add() -> menambah item ke set
game_imam.add("valorant") #jika ada akan di skip
game_ridho.add("mlbb")
#.remove() -> menghapus item dari set
game_ridho.remove("mlbb")
# len() -> menghitung jumlah item
print("ridho ada ", len (game_ridho), "=>", game_ridho)
print("imam ada ", len (game_imam), "=>", game_imam)
# union () menggabung 2 set berbeda
game_gabungan = game_imam.union(game_ridho)
total_game = len(game_gabungan)
print("game gabungan", "total game" ,"=>", game_gabungan )
# .intersection()mencari item yg kembar dari 2 set berbeda
# .difference( mencari iten yg beda dari 2 set berbeda
game_kembar = game_ridho.intersection(game_imam)
game_beda = game_ridho.difference(game_imam)
print("game kembar:", game_kembar)
print("game_beda:", game_beda)
# dist (dictionary)-> {key:value} / {kunci:isinya}
# berurutan berdasarkan key, berubah, key tidak duplikat
daftar_anime = {
    "jujutsu_kaisen": "gojo satoro",
    "one_pach_man": "saittama",
    "jigoku_raku": "sagiri",
    "naruto": "shikamaru",
    "waifu": {
      "demon_slayer": "mitsuri",
      "spy_x_family": "anya",
      "naruto": "tsunade,"
    }
}
print("daftar_anime:", daftar_anime)
print("mc one puch man:", daftar_anime["one_pach_man"])
print("waifu loli: ", daftar_anime["waifu"]["naruto"])