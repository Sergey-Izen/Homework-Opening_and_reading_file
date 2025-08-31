
# Задание 1

print("Задание 1")

def read_cook_book(filename):
   # Читает файл с рецептами и возвращает словарь cook_book
   
    cook_book = {}
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
        return cook_book
    
    i = 0
    while i < len(lines):
        # Пропускаем пустые строки
        if not lines[i]:
            i += 1
            continue
            
        # Читаем название блюда
        dish_name = lines[i]
        i += 1
        
        # Читаем количество ингредиентов
        try:
            ingredients_count = int(lines[i])
            i += 1
        except (ValueError, IndexError):
            print(f"Ошибка при чтении количества ингредиентов для блюда '{dish_name}'")
            continue
        
        # Читаем ингредиенты
        ingredients = []
        for j in range(ingredients_count):
            if i >= len(lines):
                break
                
            ingredient_line = lines[i]
            if not ingredient_line:
                i += 1
                continue
                
            # Разбиваем строку на компоненты
            parts = ingredient_line.split('|')
            if len(parts) < 3:
                print(f"Некорректный формат строки ингредиента: {ingredient_line}")
                i += 1
                continue
                
            ingredient_name = parts[0].strip()
            try:
                quantity = int(parts[1].strip())
            except ValueError:
                print(f"Некорректное количество для ингредиента '{ingredient_name}': {parts[1].strip()}")
                i += 1
                continue
                
            measure = parts[2].strip()
            
            ingredients.append({
                'ingredient_name': ingredient_name,
                'quantity': quantity,
                'measure': measure
            })
            i += 1
        
        cook_book[dish_name] = ingredients
    
    return cook_book


# Создаем словарь cook_book, вызывая функцию
cook_book = read_cook_book('recipes.txt')

# Теперь можно работать с cook_book
print("cook_book = {")
for i, (dish, ingredients) in enumerate(cook_book.items()):
    print(f"  '{dish}': [")
    for j, ingredient in enumerate(ingredients):
        end_char = ',' if j < len(ingredients) - 1 else ''
        print(f"    {{'ingredient_name': '{ingredient['ingredient_name']}', 'quantity': {ingredient['quantity']}, 'measure': '{ingredient['measure']}'}}{end_char}")
    end_char = ',' if i < len(cook_book) - 1 else ''
    print(f"    ]{end_char}")
print("}")




# Задание 2
print("Задание 2")

def get_shop_list_by_dishes(dishes, person_count, cook_book):
    
    # Возвращает словарь с ингредиентами и их количеством для заданных блюд
    
    shop_list = {}
    
    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' не найдено в cook_book!")
            continue
            
        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count
            
            if name in shop_list:
                # Если ингредиент уже есть в списке, складываем количества
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }
    
    return shop_list



# Вызов функции с параметрами
shop_list = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)

# Вывод результата
print("{")
for i, (ingredient, details) in enumerate(shop_list.items()):
    end_char = "," if i < len(shop_list) - 1 else ""
    print(f"  '{ingredient}': {{'measure': '{details['measure']}', 'quantity': {details['quantity']}}}{end_char}")
print("}")