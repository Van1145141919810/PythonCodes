# 函数返回值
ret = print("hello world")
print("ret:" + str(ret))

# 模拟计算过程
num1 = int(input("请输入num1："))
num2 = int(input("请输入num2:"))
operator = input("请输入运算符：")
#avoid "NameError: name 'result' is not defined"
result = None

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    result = num1 / num2
else:
    print("illegal operation")

print(result)
