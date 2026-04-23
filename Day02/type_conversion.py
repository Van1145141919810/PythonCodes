# （1）字符串到整数（int）转换
num_str = "123"
num_int = int(num_str)
print(num_int)  # 输出：123
# （2）整数（int）到字符串转换
num_int = 123
num_str = str(num_int)
print(num_str)  # 输出："123"
# （3）字符串到浮点数（float）转换
float_str = "3.14"
float_num = float(float_str)
print(float_num)  # 输出：3.14
# （4）浮点数（float）到字符串转换
float_num = 3.14
float_str = str(float_num)
print(float_str)  # 输出："3.14"

num1 = float(input("Please input number1:"))
num2 = float(input("Please input number2:"))


print('\n' + str(num1 + num2))
