"""
1.1 优先掌握(*****)
按索引取值
切片
长度len
成员运算in|not in
移除空白strip
切分split
循环

1.2 需要掌握(****)
lstrip&rstrip
lower&upper
startswith&endswith
rsplit
join
replace
isdigit

1.3 其他操作(**)
find|rfind|index|rindex|count
center|ljust|rjust|zfill
expandtabs
captalize|swapcase|title
is系列
"""

s = "Huang"

print(s.upper())
print(s.startswith("H"))
print(s.endswith("ng"))
print("-" * 100)

# find() and index()
print(s.find("an"))
print(s.find("adn"))  # return -1

print(s.index("an"))
# print(s.index("adn"))  # ValueError: substring not found
print("-" * 100)

# strip() 默认去两端空格或换行符
s = "\n   h#ua ng  #\n"
print(s)
print("1 " + s.strip())
# l/r strip
print("2 " + s.lstrip())
print("3 " + s.rstrip())
print("#" * 100)
# strip("") 字符串参数定向删除
print("-" * 100)

s = "#\n# #ss #d"
print("定向删除:" + s.strip("#"))  # warning:字符串中遇到空格或换行符会终止删除
print("-" * 100)

# isdigit() Return True if the string is a digit string, False otherwise.
#         必须为整型
#        ( A string is a digit string if all characters in the string are digits and there
#         is at least one character in the string )
print("apple".isdigit())
print("123apple".isdigit())
print("123.456".isdigit())
print("123".isdigit())
print("-" * 100)

# split() and join()
cities = "Chongqing|Harbin|Qingdao|Hong Kong"
ret = cities.split("|")
print(ret)
print(len(ret))
# incorrect: ret.join()
# Concatenate any number of strings.
#         The string whose method is called is inserted in between each given string.
#         The result is returned as a new string.
#         Example: '.'.join(['ab', 'pq', 'rs']) -> 'ab.pq.rs'
print(",".join(ret))
print(len(",".join(ret)))
print("-" * 100)

# replace() 替换子字符串
cities = "Chongqing|Harbin|Qingdao|Hong Kong"
new_cities = cities.replace("|", ",")
print(new_cities)
print("-" * 100)

# count:计算字符串中某个子字符串出现的次数
sentence = "PHP is the best language.PHP...PHP...PHP..."
print("出现的次数: " + str(sentence.count("PHP")))
print("-" * 100)
