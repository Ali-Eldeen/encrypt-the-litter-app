def mode1_encrypt(string, key):
    result = ""
    empty_list = [''] * key
    for i in range(len(string)):
        empty_list[i % key] += string[i]
    for i in empty_list:
        result += i
    return result

def mode1_decrypt(string, key):
    n = len(string)
    col = n // key
    extra = n % key
    parts = []
    start = 0
    for i in range(key):
        end = start + col + (1 if i < extra else 0)
        parts.append(string[start:end])
        start = end
    result = ""
    for i in range(col + 1):
        for part in parts:
            if i < len(part):
                result += part[i]
    return result

def mode2_encrypt(string, column, row):
    result = ""
    matrix = [[''] * column for _ in range(row)]
    idx = 0
    for i in range(row):
        for j in range(column):
            if idx < len(string):
                matrix[i][j] = string[idx]
                idx += 1
    for j in range(column):
        for i in range(row):
            if matrix[i][j] != '':
                result += matrix[i][j]
    return result

def mode2_decrypt(string, column, row):
    result = ""
    matrix = [[''] * column for _ in range(row)]
    idx = 0
    for j in range(column):
        for i in range(row):
            if idx < len(string):
                matrix[i][j] = string[idx]
                idx += 1
    for i in range(row):
        for j in range(column):
            if matrix[i][j] != '':
                result += matrix[i][j]
    return result

def mode3_encrypt(string, keyword):
    result = ""
    keyword = keyword.upper()
    length = len(keyword)
    keyword_order = sorted([(char, i) for i, char in enumerate(keyword)])

    matrix = [''] * length
    for i in range(len(string)):
        matrix[i % length] += string[i]
    
    for char, original_index in keyword_order:
        result += matrix[original_index]
    return result

def mode3_decrypt(string, keyword):
    result = ""
    keyword = keyword.upper()
    length = len(keyword)
    keyword_order = sorted([(char, i) for i, char in enumerate(keyword)])

    n = len(string)
    col_size = n // length
    extra = n % length

    parts = []
    start = 0
    sorted_indexes = [index for (char, index) in keyword_order]

    sizes = [col_size + (1 if i < extra else 0) for i in range(length)]
    for i in range(length):
        end = start + sizes[i]
        parts.append(string[start:end])
        start = end

    real_parts = [''] * length
    for sorted_idx, real_idx in enumerate(sorted_indexes):
        real_parts[real_idx] = parts[sorted_idx]

    result = ""
    for i in range(col_size + 1):
        for part in real_parts:
            if i < len(part):
                result += part[i]
    return result

string1 = input("Enter the string: ")
string = string1.replace(" ", "")
mode = input("Select mode: 1 (column) , 2 (matrix) , 3 (keyword column): ")
action = input("Encrypt or Decrypt? (e/d): ").lower()
result = ""

if mode == "1":
    key = int(input("Enter key (number of columns): "))
    if action == "e":
        result = mode1_encrypt(string, key)
    else:
        result = mode1_decrypt(string, key)

elif mode == "2":
    column = int(input("Enter number of columns: "))
    row = int(input("Enter number of rows: "))
    if action == "e":
        result = mode2_encrypt(string, column, row)
    else:
        result = mode2_decrypt(string, column, row)

elif mode == "3":
    keyword = input("Enter keyword: ")
    if action == "e":
        result = mode3_encrypt(string, keyword)
    else:
        result = mode3_decrypt(string, keyword)

else:
    result = "Invalid mode selected."

print(f"Result: {result}")
