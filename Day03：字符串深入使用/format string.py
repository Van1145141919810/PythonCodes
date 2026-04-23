name = "Van"
age = 19
height = 185.125

s = """
    msg:
    name:%s
    age:%s
    height:%s
""" % (name, age, height)

print(s)
# {}里面放表达式
s = f"""
    msg:
    name:{name:*<20}
    age:{age:-^20}
    height:{height:+>20.5}
    other:{1+1>2}
"""

print(s)
