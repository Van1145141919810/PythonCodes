import time


name_list = ['nick', 'egon', 'jason', 'tank', 'kevin', 'jerry']

# ❌ 错误：这不是忽略3个
# x, y, 3_, z = name_list  # SyntaxError

# ✅ 正确方法1：逐个写 _
x, y, _, _, _, z = name_list  # 忽略3个（jason, tank, kevin）

# ✅ 正确方法2：使用 *_（推荐）
x, y, *_, z = name_list  # 忽略所有中间元素（这里是3个）

# ✅ 正确方法3：明确数量
x, y, *ignore_3, z = name_list  # 更清晰的命名


print("Loading", end="")
for i in range(6):
    print(".", end="")
    time.sleep(1)
