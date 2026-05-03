import WebGames2026.settings
import os
import random
import Apps.SudokuApp.models



def get_random_matrix():
    
    filename = os.path.join(WebGames2026.settings.STATICFILES_DIRS[0], "SudokuApp", "txt", "sequence_9_digits.txt")
    if not os.path.exists(filename): raise Exception("Файл базовых последовательностей не найден")
    file = open(filename, "r")
    sequence_list = file.readlines()
    file.close()
    
    random_sequence = sequence_list[random.randint(0, len(sequence_list) - 1)]
    matrix = [
        [random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8]],
        [random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2]],
        [random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5]],
        [random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0]],
        [random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3]],
        [random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6]],
        [random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1]],
        [random_sequence[5], random_sequence[6], random_sequence[7], random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4]],
        [random_sequence[8], random_sequence[0], random_sequence[1], random_sequence[2], random_sequence[3], random_sequence[4], random_sequence[5], random_sequence[6], random_sequence[7]],
    ]

    if not valid_matrix(matrix): raise Exception("Невалидная матрица судоку")
    return matrix



def valid_matrix(matrix: list) -> bool:
    if len(matrix) != 9: return False
    for i in matrix: 
        if len(i) != 9: return False
    
    for i in range(0, 9, 1):
        for j in range(0, 9, 1):
            if i == j: continue
            for k in range(0, 9, 1):
                if matrix[i][k] == matrix[j][k]: return False
                if matrix[k][i] == matrix[k][j]: return False
    
    blocks = [
        [matrix[0][0], matrix[0][1], matrix[0][2], matrix[1][0], matrix[1][1], matrix[1][2], matrix[2][0], matrix[2][1], matrix[2][2]],
        [matrix[3][0], matrix[3][1], matrix[3][2], matrix[4][0], matrix[4][1], matrix[4][2], matrix[5][0], matrix[5][1], matrix[5][2]],
        [matrix[6][0], matrix[6][1], matrix[6][2], matrix[7][0], matrix[7][1], matrix[7][2], matrix[8][0], matrix[8][1], matrix[8][2]],
        
        [matrix[0][3], matrix[0][4], matrix[0][5], matrix[1][3], matrix[1][4], matrix[1][5], matrix[2][3], matrix[2][4], matrix[2][5]],
        [matrix[3][3], matrix[3][4], matrix[3][5], matrix[4][3], matrix[4][4], matrix[4][5], matrix[5][3], matrix[5][4], matrix[5][5]],
        [matrix[6][3], matrix[6][4], matrix[6][5], matrix[7][3], matrix[7][4], matrix[7][5], matrix[8][3], matrix[8][4], matrix[8][5]],
        
        [matrix[0][6], matrix[0][7], matrix[0][8], matrix[1][6], matrix[1][7], matrix[1][8], matrix[2][6], matrix[2][7], matrix[2][8]],
        [matrix[3][6], matrix[3][7], matrix[3][8], matrix[4][6], matrix[4][7], matrix[4][8], matrix[5][6], matrix[5][7], matrix[5][8]],
        [matrix[6][6], matrix[6][7], matrix[6][8], matrix[7][6], matrix[7][7], matrix[7][8], matrix[8][6], matrix[8][7], matrix[8][8]],
    ]

    for i in range(0, 9, 1):
        for j in range(0, 9, 1):
            if i == j: continue
            for k in range(0, 9, 1):
                if blocks[k][i] == blocks[k][j]: return False
        
    return True



def get_task_matrix(matrix, level):
    if level <= 0: return matrix
    
    row = random.randint(0, 8)
    column = random.randint(0, 8)

    while matrix[row][column] == 0 or matrix[row][column] == ''or matrix[row][column] == ' ' or matrix[row][column] == '-' or matrix[row][column] == '0' or matrix[row][column] == None:
        row = random.randint(0, 8)
        column = random.randint(0, 8)

    matrix[row][column] = ' '
    return get_task_matrix(matrix, level - 1)



def get_random_task_matrix():
    level = random.randint(1, 75)
    return get_task_matrix(get_random_matrix(), level)



def parse_matrix_to_str(matrix):
    result = ""
    for row in matrix:
        for cell in row:
            if cell == 0 or cell == '' or cell == ' ' or cell == '-' or cell == '0' or cell == None: result += "-"
            else: result += cell
    if len(result) != 81: raise Exception("Ошибка преобразования матрицы в строку: количество символов не равно 81!")
    return result



def parse_str_to_matrix(data: str):
    if len(data) != 81: raise Exception("Ошибка преобразования строки в матрицу: количество символов не равно 81!")
    result_str = ""
    for item in data:
        if item == "-": result_str += " "
        else: result_str += item
    result = [
        [result_str[0], result_str[1], result_str[2], result_str[3], result_str[4], result_str[5], result_str[6], result_str[7], result_str[8]],
        [result_str[9], result_str[10], result_str[11], result_str[12], result_str[13], result_str[14], result_str[15], result_str[16], result_str[17]],
        [result_str[18], result_str[19], result_str[20], result_str[21], result_str[22], result_str[23], result_str[24], result_str[25], result_str[26]],
        [result_str[27], result_str[28], result_str[29], result_str[30], result_str[31], result_str[32], result_str[33], result_str[34], result_str[35]],
        [result_str[36], result_str[37], result_str[38], result_str[39], result_str[40], result_str[41], result_str[42], result_str[43], result_str[44]],
        [result_str[45], result_str[46], result_str[47], result_str[48], result_str[49], result_str[50], result_str[51], result_str[52], result_str[53]],
        [result_str[54], result_str[55], result_str[56], result_str[57], result_str[58], result_str[59], result_str[60], result_str[61], result_str[62]],
        [result_str[63], result_str[64], result_str[65], result_str[66], result_str[67], result_str[68], result_str[69], result_str[70], result_str[71]],
        [result_str[72], result_str[73], result_str[74], result_str[75], result_str[76], result_str[77], result_str[78], result_str[79], result_str[80]]
    ]
    return result



def get_random_task_matrix_by_level(level: int):
    initial_matrix = get_random_matrix()
    matrix = list()
    for row in initial_matrix:
        row_matrix = list()
        for cell in row: row_matrix.append(cell)
        matrix.append(row_matrix)
    return (initial_matrix, get_task_matrix(matrix, level))



def check_game_completed(game: Apps.SudokuApp.models.Game):
    user_matrix = parse_str_to_matrix(game.task)
    game_matrix = parse_str_to_matrix(game.matrix)
    for move in Apps.SudokuApp.models.GamerMove.objects.filter(game=game):
        if str(user_matrix[move.row][move.column]).isdigit(): raise Exception(f"Некорреткный ход: в ячейке [{move.row}][{move.column}] находится базовое значение")
        user_matrix[move.row][move.column] = str(move.value)
    for row in user_matrix:
        for cell in row:
            if not str(cell).isdigit(): return False
    for row in range(0, 9, 1):
        for column in range(0, 9, 1):
            if user_matrix[row][column] != game_matrix[row][column]: return False
    return True





