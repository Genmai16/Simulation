import math
import numpy as np

# 格子数: x方向15分割 (B..P), y方向15分割 (2..16)
# nx, ny = 15, 15
nx, ny = 17, 17

# セル中心を評価点とする場合の無次元座標 (x/W, y/H)
x = (np.arange(nx) + 0.5) / nx
y = (np.arange(ny) + 0.5) / ny
X, Y = np.meshgrid(x, y)

H_over_W = ny / nx
T_exact = np.full_like(X, 20.0)
coef = 4.0 * (100.0 - 20.0) / math.pi

# 奇数項 m = 1, 3, ..., 99 まで足し合わせ
for m in range(1, 100, 2):
    term = (
            np.sin(m * math.pi * X)
            * np.sinh(m * math.pi * H_over_W * Y)
            / math.sinh(m * math.pi * H_over_W)
    )
    T_exact += (coef / m) * term

# 例: 中央付近 (行インデックス7, 列インデックス7 -> セルI9付近)
print(f"上部付近の解析解: {T_exact[1, 7]:.2f} ℃")
print(f"中央付近の解析解: {T_exact[8, 8]:.2f} ℃")
print(f"熱源付近の解析解: {T_exact[15, 7]:.2f} ℃")
