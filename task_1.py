def total_salary(path: str) -> tuple[int, float]:
    total = 0
    count = 0
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                data = line.strip().split(',')
                if len(data) == 2:
                    try:
                        total += int(data[1])
                        count += 1
                    except ValueError:
                        continue
        if count == 0:
            return 0, 0.0
        return total, total / count
    except FileNotFoundError:
        print("Файл не знайдено.")
        return 0, 0.0

total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")