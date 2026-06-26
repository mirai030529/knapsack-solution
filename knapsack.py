capacity = 45

# 各品物の容量
weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]

# 各品物の値段
values = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

n = len(weights)

max_value = 0
best_weight = 0
best_items = []

# 2^n 通りをすべて調べる
for bit in range(2 ** n):
    total_weight = 0
    total_value = 0
    selected_items = []

    for i in range(n):
        # i番目の品物を選ぶ場合
        if bit & (1 << i):
            total_weight += weights[i]
            total_value += values[i]
            selected_items.append(i + 1)  # 品物番号は1から始まる

    # 容量以内で、値段の合計が最大なら更新
    if total_weight <= capacity and total_value > max_value:
        max_value = total_value
        best_weight = total_weight
        best_items = selected_items

print("選ぶ品物:", best_items)
print("合計容量:", best_weight)
print("最大値段:", max_value)