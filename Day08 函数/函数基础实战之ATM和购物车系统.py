def inp_username_pwd():
    """获取用户输入的用户名和密码"""
    username_inp = input("请输入你的用户名：")
    pwd_inp = input("请输入你的密码：")
    return username_inp, pwd_inp


def register():
    """注册功能"""
    print("欢迎来到注册功能")

    # 获取用户输入的用户名和密码
    username_inp, pwd_inp = inp_username_pwd()

    # 将用户名和密码保存到user_info.txt文件中
    with open("user_info.txt", "a", encoding="utf-8") as fa:
        fa.write(f"{username_inp}:{pwd_inp}\n")
    print("注册成功！")


# register()

# 存储已登录的用户名
username_list = []


def login():
    """登录功能"""
    print("欢迎来到登录功能")

    # 如果已经登录了，就不允许重复登录
    if username_list:
        print("已经登录，请勿重复登录")
        return

    # 允许用户尝试3次
    count = 0
    while count < 3:
        # 获取用户名和密码
        username_inp, pwd_inp = inp_username_pwd()

        # 打开文件，检查用户名和密码
        with open("user_info.txt", "r", encoding="utf8") as fr:
            for user_info in fr:
                user_info = user_info.strip()  # 去掉多余的空格和换行
                username, pwd = user_info.split(":")  # 分割用户名和密码
                # 检查用户名和密码是否匹配
                if username == username_inp and pwd == pwd_inp:
                    print("登录成功")
                    username_list.append(username_inp)  # 将用户名加入已登录列表
                    return
            print("账号密码错误")  # 登录失败提示
        count += 1
    print("登录失败，尝试次数超过3次")


# login()


def logout():
    """注销功能"""
    print("欢迎来到注销功能")

    if not username_list:  # 如果没有登录
        print("请登录后使用该功能")
        return

    # 注销操作
    username_list.clear()  # 清空已登录的用户名列表
    print("注销成功")


# username_list = ['van']
# logout()

# 商品字典
prize_dict = {
    "0": "芭比娃娃",
    "1": "变形金刚",
    "2": "psp游戏机",
    "3": "奥特曼",
    "4": "遥控飞机",
    "5": "chongqiwawa",
}

# 购物车字典
shopping_car_dict = {}


def shopping():
    """购物功能"""
    print("欢迎来到购物功能")

    # 检查用户是否登录
    if not username_list:
        print("请登录后使用该功能")
        return

    print("商品列表：")
    print(
        """  
        0 芭比娃娃
        1 变形金刚
        2 psp游戏机
        3 奥特曼
        4 遥控飞机
        5 chongqiwawa
    """
    )

    prize_choice = input("请输入你需要购买的商品编号：")
    # 获取商品名称
    prize_name = prize_dict[prize_choice]
    # 将商品加入购物车
    if prize_name in shopping_car_dict:
        shopping_car_dict[prize_name] += 1
    else:
        shopping_car_dict[prize_name] = 1

    print(f"消费成功：{prize_name}，当前购物车：{shopping_car_dict}")


# username_list = ["van"]
# shopping()


def shopping_car():
    """查看购物车功能"""
    print("查看购物车功能")

    if not username_list:
        print("请登录后使用该功能")
        return

    print(f"购物车内容：{shopping_car_dict}")

    # 清空购物车
    shopping_car_dict.clear()
    print("购物车已清空")


# shopping_car_dict = {999:"test"}
# username_list = ["van"]
# shopping_car()

# 定义各个功能的字典
func_dict = {
    "1": register,
    "2": login,
    "3": logout,
    "4": shopping,
    "5": shopping_car,
}

# 主程序循环
while True:
    print(
        """
    1 注册
    2 登录
    3 注销
    4 购物
    5 购物车
    q 退出
    """
    )
    func_choice = input("请选择你要选择的功能(输入q退出):")
    if func_choice == "q":
        break

    if func_choice not in func_dict:
        print("输入无效，请重新选择")
        continue

    func_dict[func_choice]()  # 执行对应功能
