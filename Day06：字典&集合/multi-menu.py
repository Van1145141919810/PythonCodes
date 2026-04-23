menu = {
    "北京": {
        "海淀": {
            "五道口": {"soho": {}, "网易": {}, "google": {}},
            "中关村": {
                "爱奇艺": {},
                "汽车之家": {},
                "youku": {},
            },
            "上地": {
                "百度": {},
            },
        },
        "昌平": {
            "沙河": {
                "老男孩": {},
                "北航": {},
            },
            "天通苑": {},
            "回龙观": {},
        },
        "朝阳": {},
        "东城": {},
    },
    "上海": {
        "闵行": {"人民广场": {"炸鸡店": {}}},
        "闸北": {"火车站": {"携程": {}}},
        "浦东": {},
    },
    "山东": {},
}


def navigate_menu(menu):
    """多级菜单导航系统"""
    layers = [menu]

    while True:
        current_layer = layers[-1]
        current_options = list(current_layer.keys())

        print("\n" + "=" * 40)
        if current_layer:
            print("可用选项：")
            for index, name in enumerate(current_options, 1):
                print(f"  {index}. {name}")
        else:
            print("当前目录为空，没有下级菜单。")

        print("  b. 返回上一级")
        print("  q. 退出程序")
        print("=" * 40)

        choice = input("请选择（输入序号/名称/b/q）：").strip()

        if choice.lower() == "q":
            print("程序结束。")
            break

        if choice.lower() == "b":
            if len(layers) > 1:
                layers.pop()
                print("已返回上一级。")
            else:
                print("已经在顶层，无法返回。")
            continue

        if not current_layer:
            print("当前层没有内容，只能返回上一级或退出。")
            continue

        # 如果输入的是序号，先转换成对应的菜单名称
        if choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(current_options):
                choice = current_options[index]
            else:
                print("序号无效，请重新输入。")
                continue

        if choice in current_layer:
            layers.append(current_layer[choice])
            print(f"已进入：{choice}")
        else:
            print(f"没有这个选项：{choice}")


# 旧版本：保留原始写法，方便对照学习
# def navigate_menu(menu):
#     """多级菜单导航系统"""
#     layers = [menu]
#
#     while True:
#         cur = layers[-1]
#         # print(len(cur))
#         if not cur:
#             print("Empty.")
#         print("\n" + "=" * 40)
#         print("可用选项:")
#         for i, key in enumerate(cur, 1):
#             print(f"  {i}. {key}")
#         print("  b. 返回上一级")
#         print("  q. 退出程序")
#         print("=" * 40)
#
#         choice = input("Please input:").strip()
#         if choice.lower() == "q":
#             print("OVER.")
#             break
#         elif choice.lower() == "b":
#             if len(layers) > 1:
#                 layers.pop()
#                 print("已返回上一级")
#             else:
#                 print("已经在顶层，无法返回")
#             continue
#         elif choice.isdigit():
#             idx = int(choice) - 1
#             keys = list(cur.keys())
#             # print("keys:", keys)
#             if 0 <= idx < len(keys):
#                 layers.append(cur[keys[idx]])
#                 print(f"已进入: {keys[idx]}")
#             else:
#                 print("序号无效，请重新选择")
#                 continue
#         else:
#             print("输入无效，请重新选择")


# 启动导航
navigate_menu(menu)
