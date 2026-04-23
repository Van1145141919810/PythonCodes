"""
HTTP基础 - 必须记住的GET和POST模式
AI Agent 90%的工作就是发HTTP请求
"""

import httpx

# ===== 1. GET请求 - 获取数据 =====
def get_example():
    """从GitHub获取公开事件"""
    url = "https://api.github.com/events"
    
    # 最简模式
    response = httpx.get(url)
    
    # 必须检查状态码
    if response.status_code == 200:
        data = response.json()  # 解析JSON
        print(f"获取到{len(data)}条事件")
        print(f"第一条: {data[0]['type']}")
    else:
        print(f"请求失败: {response.status_code}")
    
    # 记住：.json() 解析JSON响应
    #      .text   获取原始文本


# ===== 2. POST请求 - 调用LLM API =====
def post_example():
    """调用OpenAI风格API - Agent最常用"""
    url = "https://api.openai.com/v1/chat/completions"
    
    # 关键三要素：headers, json, timeout
    headers = {
        "Authorization": "Bearer YOUR_API_KEY",  # 认证
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "gpt-3.5-turbo",
        "messages": [
            {"role": "user", "content": "Say hello"}
        ],
        "temperature": 0.7
    }
    
    # 执行POST请求
    response = httpx.post(
        url,
        headers=headers,
        json=data,  # 注意是json参数不是data！
        timeout=30.0
    )
    
    if response.status_code == 200:
        result = response.json()
        # OpenAI返回格式：result['choices'][0]['message']['content']
        reply = result['choices'][0]['message']['content']
        print(f"AI回复: {reply}")
    else:
        print(f"调用失败: {response.status_code}")
        print(f"错误信息: {response.text}")


# ===== 必须记住的关键点 =====
"""
1. 永远用 status_code 检查结果
2. POST请求用 json= 传数据，不是 data=
3. 永远设置 timeout
4. response.json() 解析JSON
"""

if __name__ == "__main__":
    get_example()
    print("\n" + "="*50 + "\n")
    post_example()