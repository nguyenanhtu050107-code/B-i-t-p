def knight_moves(i, j, rows, cols):
    # 8 hướng quân mã có thể đi
    directions = [
        (-2, -1), (-2, +1),
        (-1, -2), (-1, +2),
        (+1, -2), (+1, +2),
        (+2, -1), (+2, +1)
    ]
    
    result = []
    for di, dj in directions:
        ni = i + di
        nj = j + dj
        # Kiểm tra có nằm trong ma trận không (dùng index từ 0)
        if 0 <= ni < rows and 0 <= nj < cols:
            result.append((ni, nj))
    
    return result


#Test 
print(knight_moves(0, 0, 8, 8))  # góc trên trái bàn cờ
print(knight_moves(3, 3, 8, 8))  # ô giữa bàn cờ
    
    
    
