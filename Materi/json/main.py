import json
print("MATERI 12 - JSON")
prin("-----------")
file_json_path = r"C:\Users\LOQ\Desktop\Belajar Python\json\rukun_islam.json" with open(file_json_path, "r") as file_json:
    data_json = json.load(file_json)
    print(f"judul file {data_json['judul']}")