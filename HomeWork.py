
# Задача № 1
def read_book_file(file_):
    # f = open(file_, "r")
    with open(file_, 'r', encoding='utf-8') as f:
        cook_book = {}
        for line in f:
            dish_name = line.strip()
            
            ingredients = []
            count = int(f.readline().strip())
            for _ in range(count):
                ingredient = {}
                m = f.readline().strip().split(' | ')
                ingredient['ingredient_name'] = m[0]
                ingredient['quantity'] = int(m[1])
                ingredient['measure'] = m[2]
                ingredients.append(ingredient)
                
            cook_book[dish_name] = ingredients
            f.readline()
               
                # print(m)

                # print(ingredient)

    return cook_book


# Задача № 2
def get_shop_list_by_dishes(dishes, person_count):
    book = read_book_file('recipes.txt')
    cook = {}
    for dish in dishes:
        for ingridient in book[dish]:
            # cook.setdefault(ingridient['ingredient_name'])
            name = ingridient['ingredient_name']
            measure = ingridient['measure']
            quantity = ingridient['quantity'] * person_count

            if name in cook:
                cook[name]['quantity'] += quantity
            else:
                ing = {}
                ing['measure'] = measure
                ing['quantity'] = quantity
                cook[ingridient['ingredient_name']] = ing  

    return cook


# Задача № 3

def get_strings_file(file_):
    with open(file_, 'r', encoding='utf-8') as f:
        strings = f.readlines()
        file = {}
        file['name'] = file_
        file['count'] = len(strings)
        file['strings'] = strings
        return file


def merge_file(m_Files, O_file):
    m_Files.sort(key = lambda file_info: file_info['count'])
    with open(O_file, 'w', encoding='UTF-8') as f:
        for item in m_Files:
            f.write(f"{item['name']}\n")
            f.write(f"{item['count']}\n")
            for string in item['strings']:
                f.write(f'{string.strip()}\n')

m_files = [get_strings_file('1.txt'), get_strings_file('2.txt'), get_strings_file('3.txt')]
merge_file(m_files, 'End_file.txt')