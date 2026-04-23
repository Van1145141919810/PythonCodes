s = "hello\nworld"

print(str(s))  # 输出：
# hello
# world（换行生效）

print(repr(s))  # 输出：'hello\nworld'（看到转义序列）
# 注意：repr会保留引号

# 关键区别：
print(str(s) == s)  # True（内容相同）
print(repr(s) == s)  # False（repr多了引号和转义）
print(eval(repr(s)) == s)  # True（repr可以被eval还原）
