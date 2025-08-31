def get_file_info(filename):
    
    #Возвращает информацию о файле: имя и количество строк
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            return {
                'filename': filename,
                'line_count': len(lines),
                'content': lines
            }
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
        return None


def merge_files(file_list, output_filename):
    
    # Объединяет файлы в один с сортировкой по количеству строк
    
    files_info = []
    
    # Собираем информацию о всех файлах
    for filename in file_list:
        file_info = get_file_info(filename)
        if file_info:
            files_info.append(file_info)
    
    # Сортируем файлы по количеству строк
    files_info.sort(key=lambda x: x['line_count'])
    
    # Записываем в выходной файл
    try:
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            for file_info in files_info:
                # Записываем служебную информацию
                output_file.write(f"{file_info['filename']}\n")
                output_file.write(f"{file_info['line_count']}\n")
                
                # Записываем содержимое файла
                for line in file_info['content']:
                    output_file.write(line)
                
                # Добавляем пустую строку между файлами (если это не последний файл)
                if file_info != files_info[-1]:
                    output_file.write("\n")
                    
        print(f"Файлы успешно объединены в {output_filename}")
        
    except IOError:
        print(f"Ошибка при записи в файл {output_filename}")

files_to_merge = ['1.txt', '2.txt', '3.txt'] 
merge_files(files_to_merge, 'merged_result.txt')