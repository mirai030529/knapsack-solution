# ナップサック問題を動的計画法で解くプログラム

capacity = 45

weights = [4, 8, 3, 5, 9, 2, 3, 1, 5, 2, 4, 2, 7, 10, 3, 13, 11, 8]
values  = [6, 12, 4, 3, 7, 1, 3, 2, 7, 3, 4, 2, 10, 13, 5, 16, 14, 9]

n = len(weights)

# dp[i][w]
# i番目までの品物を使って、容量w以内で得られる最大値段
dp = [[0] * (capacity + 1) for _ in range(n + 1)]

# DP表を作る
for i in range(1, n + 1):
    for w in range(capacity + 1):

        # i番目の品物を選ばない場合
        dp[i][w] = dp[i - 1][w]

        # i番目の品物を選ぶ場合
        if weights[i - 1] <= w:
            dp[i][w] = max(
                dp[i][w],
                dp[i - 1][w - weights[i - 1]] + values[i - 1]
            )

# 選んだ品物を復元する
selected_items = []
w = capacity

for i in range(n, 0, -1):
    # dpの値が変わっていれば、その品物を選んだということ
    if dp[i][w] != dp[i - 1][w]:
        selected_items.append(i)
        w -= weights[i - 1]

selected_items.reverse()

total_weight = sum(weights[i - 1] for i in selected_items)
total_value = sum(values[i - 1] for i in selected_items)

print("選ぶ品物:", selected_items)
print("合計容量:", total_weight)
print("最大値段:", total_value)