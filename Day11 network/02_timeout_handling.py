"""
文件名：02_timeout_handling.py
作用：学会设置超时，防止Agent卡死
"""

import httpx

# ===== 第1部分：为什么需要超时？ =====
def why_timeout():
    """
    演示不设超时的后果
    """
    
    # 假设有个很慢的API
    url = "https://httpbin.org/delay/10"  # 这个API会故意等10秒才返回
    
    print("开始请求（不设超时）...")
    
    try:
        # ❌ 错误：不设超时
        response = httpx.get(url)
        # 如果网络慢或API挂了，这行可能会卡几分钟！
        print("请求完成")
    except Exception as e:
        print(f"出错了：{e}")
    
    print("这行代码可能要等很久才能执行...")


# ===== 第2部分：最简单的超时 =====
def simple_timeout():
    """
    最简单的超时设置 - 记住这个！
    """
    
    url = "https://httpbin.org/delay/5"  # 这个API会等5秒
    
    try:
        # ✅ 正确：设置5秒超时
        # 意思是：5秒内没返回结果，就放弃
        response = httpx.get(url, timeout=5.0)
        print("请求成功！")
        
    except httpx.TimeoutException:
        # 捕获超时异常
        print("❌ 请求超时了！5秒没响应")
        
    except Exception as e:
        print(f"❌ 其他错误：{e}")
    
    print("这行代码会立即执行，不会被卡住")


# ===== 第3部分：三种超时类型（必须理解！）=====
def three_timeout_types():
    """
    打电话的比喻理解三种超时：
    
    1. ConnectTimeout：拨号没人接（对方服务器挂了）
    2. ReadTimeout：接通了但对方不说话（LLM在思考）
    3. WriteTimeout：自己说话太慢（上传大文件）
    """
    
    # 精细控制三种超时
    timeout = httpx.Timeout(
        connect=5.0,    # 连接超时：5秒内连不上就算失败
        read=30.0,      # 读取超时：30秒内没收到数据就算失败（LLM用这个）
        write=5.0,      # 写入超时：5秒内发不完数据就算失败
        pool=5.0        # 连接池超时：从连接池拿连接等5秒
    )
    
    url = "https://api.openai.com/v1/chat/completions"
    
    try:
        # 使用精细超时
        response = httpx.post(
            url,
            headers={"Authorization": "Bearer YOUR_KEY"},
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": "Hello"}]
            },
            timeout=timeout  # 使用上面定义的timeout对象
        )
        
        print("请求成功")
        
    except httpx.ConnectTimeout:
        # 场景：OpenAI的服务器挂了，或者你网络断了
        print("❌ 连接超时：网络不通或服务器挂了")
        
    except httpx.ReadTimeout:
        # 场景：LLM生成太慢，或者prompt太长
        print("❌ 读取超时：LLM思考太久")
        print("  可能原因：prompt太长，或者模型太慢")
        print("  解决方法：简化prompt，或延长read超时")
        
    except httpx.WriteTimeout:
        # 场景：上传的数据太大
        print("❌ 写入超时：上传数据太慢")
        print("  可能原因：网络上传慢，或数据太大")
        
    except Exception as e:
        print(f"❌ 其他错误：{e}")


# ===== 第4部分：LLM调用的标准超时配置 =====
def llm_timeout_config():
    """
    调用LLM的推荐超时设置
    这是你在面试中要能脱口而出的！
    """
    
    # 标准配置（记住这个！）
    timeout = httpx.Timeout(
        connect=10.0,   # 10秒连不上就算了（网络问题）
        read=60.0,      # 60秒读取时间（LLM生成时间）
        write=10.0,     # 10秒上传时间（prompt一般不大）
        pool=10.0       # 10秒等连接池
    )
    
    # 为什么这么设？
    """
    connect=10: 连不上基本就是网络问题，10秒足够判断
    read=60:    GPT-4生成复杂回答可能要30-40秒，给60秒宽松点
    write=10:   普通prompt几毫秒就传完了，10秒足够
    pool=10:    连接池通常很快，10秒是极限
    """
    
    return timeout


# ===== 第5部分：实用函数 =====
def call_llm_safely(prompt):
    """
    安全的LLM调用函数 - 背下这个模板！
    """
    
    # 1. 定义超时
    timeout = httpx.Timeout(
        connect=10.0,
        read=60.0,  # LLM调用重点是read超时
        write=10.0
    )
    
    try:
        # 2. 发送请求
        response = httpx.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": "Bearer YOUR_KEY"},
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=timeout
        )
        
        # 3. 检查状态码
        if response.status_code == 200:
            return response.json()
        else:
            print(f"HTTP错误：{response.status_code}")
            return None
            
    except httpx.ConnectTimeout:
        print("网络连接失败，请检查网络")
        return None
    except httpx.ReadTimeout:
        print("LLM响应超时，可能prompt太复杂")
        return None
    except httpx.TimeoutException:
        print("请求超时")
        return None
    except Exception as e:
        print(f"未知错误：{e}")
        return None


# ===== 第6部分：不同场景的超时建议 =====
def timeout_recommendations():
    """
    不同场景的超时设置参考
    """
    
    timeouts = {
        "简单LLM调用": {
            "connect": 5,
            "read": 30,    # GPT-3.5一般很快
            "write": 5
        },
        "复杂LLM调用": {
            "connect": 10,
            "read": 120,   # GPT-4处理长文本可能慢
            "write": 10
        },
        "流式响应": {
            "connect": 10,
            "read": None,  # 流式不设read超时，让服务器慢慢推
            "write": 10
        },
        "批量调用": {
            "connect": 30,  # 批量可能排队，给长点
            "read": 300,    # 5分钟
            "write": 30
        }
    }
    
    for scenario, config in timeouts.items():
        print(f"\n{scenario}:")
        for k, v in config.items():
            print(f"  {k}: {v}" + ("秒" if v else "（不设限）"))


# ===== 第7部分：最简实用版 =====
def minimal_timeout_example():
    """
    你只需要记住这个函数就够了！
    这是最常用的模式
    """
    
    def call_api(url, timeout_seconds=30):
        """通用API调用函数"""
        try:
            response = httpx.get(url, timeout=timeout_seconds)
            return response.json() if response.status_code == 200 else None
        except httpx.TimeoutException:
            print(f"请求超时（{timeout_seconds}秒）")
            return None
    
    # 使用示例
    data = call_api("https://api.github.com/events", timeout_seconds=10)
    if data:
        print(f"获取到{len(data)}条数据")
    else:
        print("获取失败")


# ===== 运行代码 =====
if __name__ == "__main__":
    print("=== 1. 为什么需要超时？ ===")
    # why_timeout()  # 这个会卡住，所以注释掉
    
    print("\n=== 2. 简单超时示例 ===")
    simple_timeout()
    
    print("\n=== 3. 三种超时类型 ===")
    three_timeout_types()
    
    print("\n=== 4. 不同场景超时建议 ===")
    timeout_recommendations()
    
    print("\n=== 5. 记住这个模板 ===")
    print("""
标准超时配置模板：

timeout = httpx.Timeout(
    connect=10.0,   # 连接超时
    read=60.0,      # 读取超时（最重要！）
    write=10.0      # 写入超时
)

try:
    response = httpx.post(url, timeout=timeout)
except httpx.ConnectTimeout:
    # 处理连接超时
except httpx.ReadTimeout:
    # 处理读取超时
except httpx.TimeoutException:
    # 处理其他超时
    """)