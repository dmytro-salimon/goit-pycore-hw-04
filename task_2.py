def get_cats_info(path: str) -> list[dict]:
    cats_info = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                data = line.strip().split(',')
                if len(data) == 3:
                    cats_info.append({
                        "id": data[0],
                        "name": data[1],
                        "age": data[2]
                    })
        return cats_info
    except FileNotFoundError:
        print("Файл не знайдено.")
        return []

cats_info = get_cats_info("cats_file.txt")
print(cats_info)