"""
文件名：03_error_handling.py
作用：学会处理各种错误，让Agent更健壮
"""

import httpx
import time

# ===== 第1部分：HTTP状态码速记表 =====
"""
必须背下来的状态码：

2xx - 成功
200 OK: 成功！一切正常

4xx - 客户端错误（你这边的问题）
401 Unauthorized: API Key 错了 ❌（最常见！）
403 Forbidden: 没权限（没钱了？）
404 Not Found: 地址写错了
429 Too Many Requests: 调用太频繁，被限流了 ⏰

5xx - 服务器错误（对方的问题）
500 Internal Server Error: 服务器炸了 💥
502 Bad Gateway: 网关错误
503 Service Unavailable: 服务不可用
504 Gateway Timeout: 网关超时
"""

# ===== 第2部分：基础错误处理 =====
def basic_error_handling():
    """
    最基本的错误处理 - 必须掌握！
    """
    
    url = "https://api.github.com/users/octocat"
    
    try:
        # 发送请求
        response = httpx.get(url, timeout=10.0)
        
        # 第一步：检查状态码（最重要！）
        if response.status_code == 200:
            # 成功：解析数据
            data = response.json()
            print(f"✅ 成功！用户登录名：{data['login']}")
            
        elif response.status_code == 401:
            # API Key错误
            print("❌ 401：认证失败，检查API Key")
            
        elif response.status_code == 403:
            # 权限不足
            print("❌ 403：没有权限，可能余额不足")
            
        elif response.status_code == 404:
            # 地址错了
            print("❌ 404：地址不存在，检查URL")
            
        elif response.status_code == 429:
            # 被限流了
            print("⚠️ 429：请求太频繁，稍等再试")
            
        elif response.status_code >= 500:
            # 服务器错误
            print(f"⚠️ {response.status_code}：服务器出错了，稍后重试")
            
        else:
            # 其他状态码
            print(f"未知状态码：{response.status_code}")
            
    except httpx.ConnectError:
        print("❌ 连接错误：网络不通或服务器挂了")
    except httpx.TimeoutException:
        print("❌ 超时错误：请求超时")
    except Exception as e:
        print(f"❌ 未知错误：{e}")


# ===== 第3部分：不同错误的处理策略 =====
def error_handling_strategies():
    """
    针对不同错误，采取不同策略
    """
    
    def call_api_with_strategy():
        """演示不同错误的处理策略"""
        
        try:
            response = httpx.get(
                "https://api.example.com/data",
                timeout=10.0
            )
            
            if response.status_code == 200:
                # 成功：正常返回数据
                return response.json()
                
            elif response.status_code == 401:
                # API Key错误：需要人工干预，直接报错
                raise Exception("API Key无效，请检查配置")
                
            elif response.status_code == 429:
                # 限流：等待后重试
                retry_after = int(response.headers.get('Retry-After', 5))
                print(f"被限流了，等待{retry_after}秒")
                time.sleep(retry_after)
                return call_api_with_strategy()  # 递归重试
                
            elif response.status_code >= 500:
                # 服务器错误：短暂等待后重试
                print("服务器错误，2秒后重试")
                time.sleep(2)
                return call_api_with_strategy()
                
            else:
                # 其他错误
                print(f"未处理的错误码：{response.status_code}")
                return None
                
        except httpx.TimeoutException:
            # 超时：可以重试
            print("超时，重试...")
            time.sleep(1)
            return call_api_with_strategy()
            
        except Exception as e:
            print(f"错误：{e}")
            return None
    
    return call_api_with_strategy()


# ===== 第4部分：LLM调用的完整错误处理 =====
def llm_error_handling(prompt):
    """
    LLM调用的完整错误处理模板
    这是你在面试中要能写出来的！
    """
    
    try:
        response = httpx.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": "Bearer YOUR_KEY"},
            json={
                "model": "gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=httpx.Timeout(connect=10, read=30, write=10)
        )
        
        # 根据状态码处理
        if response.status_code == 200:
            # ✅ 成功
            result = response.json()
            return {
                "success": True,
                "data": result['choices'][0]['message']['content']
            }
            
        elif response.status_code == 401:
            # ❌ API Key错误
            return {
                "success": False,
                "error": "invalid_api_key",
                "message": "API Key无效，请检查环境变量"
            }
            
        elif response.status_code == 429:
            # ⚠️ 限流
            retry_after = response.headers.get('Retry-After', '5')
            return {
                "success": False,
                "error": "rate_limited",
                "retry_after": int(retry_after),
                "message": f"请求太频繁，{retry_after}秒后再试"
            }
            
        elif response.status_code >= 500:
            # 💥 服务器错误
            return {
                "success": False,
                "error": "server_error",
                "retryable": True,  # 可以重试
                "message": "OpenAI服务器错误"
            }
            
        else:
            # ❓ 未知错误
            return {
                "success": False,
                "error": "unknown",
                "status_code": response.status_code,
                "message": response.text
            }
            
    except httpx.ConnectTimeout:
        return {
            "success": False,
            "error": "connect_timeout",
            "retryable": True,
            "message": "连接超时"
        }
    except httpx.ReadTimeout:
        return {
            "success": False,
            "error": "read_timeout",
            "retryable": True,
            "message": "读取超时"
        }
    except Exception as e:
        return {
            "success": False,
            "error": "exception",
            "message": str(e)
        }


# ===== 第5部分：重试装饰器 =====
def retry(max_attempts=3, delay=1):
    """
    简单的重试装饰器
    理解这个模式，面试很加分！
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    result = func(*args, **kwargs)
                    
                    # 如果返回的是字典且包含错误信息
                    if isinstance(result, dict) and not result.get('success', True):
                        error = result.get('error', '')
                        # 只有可以重试的错误才继续
                        if result.get('retryable') and attempt < max_attempts - 1:
                            print(f"第{attempt + 1}次失败，{delay}秒后重试...")
                            time.sleep(delay)
                            continue
                    
                    return result
                    
                except Exception as e:
                    if attempt < max_attempts - 1:
                        print(f"第{attempt + 1}次失败：{e}，重试...")
                        time.sleep(delay)
                    else:
                        print(f"全部重试失败：{e}")
                        return {"success": False, "error": str(e)}
            
            return {"success": False, "error": "max_retries_exceeded"}
        return wrapper
    return decorator


# 使用装饰器
@retry(max_attempts=3, delay=2)
def call_with_retry():
    """带重试的API调用"""
    return llm_error_handling("Hello")


# ===== 第6部分：实际应用示例 =====
def practical_example():
    """
    实际开发中的错误处理
    """
    
    def get_weather(city):
        """获取天气信息"""
        
        try:
            # 调用天气API
            response = httpx.get(
                f"https://api.weather.com/{city}",
                headers={"API-Key": "YOUR_KEY"},
                timeout=10.0
            )
            
            # 状态码处理
            if response.status_code == 200:
                data = response.json()
                return f"{city}的天气：{data['weather']}"
                
            elif response.status_code == 401:
                return "API Key配置错误"
                
            elif response.status_code == 404:
                return f"找不到城市：{city}"
                
            elif response.status_code == 429:
                return "请求太频繁，稍后再试"
                
            else:
                return f"天气服务出错（{response.status_code}）"
                
        except httpx.TimeoutException:
            return "天气服务响应超时"
        except httpx.ConnectError:
            return "网络连接失败"
        except Exception as e:
            return f"未知错误：{e}"
    
    # 测试
    print(get_weather("beijing"))


# ===== 第7部分：最简实用版 =====
def minimal_error_handling():
    """
    你只需要记住这个模式！
    """
    
    def safe_api_call(url):
        """安全的API调用模板"""
        try:
            # 1. 发送请求
            response = httpx.get(url, timeout=10.0)
            
            # 2. 检查状态码
            if response.status_code == 200:
                return response.json()  # 成功
            elif response.status_code == 401:
                print("认证失败")
                return None
            elif response.status_code == 429:
                print("请求太频繁")
                return None
            else:
                print(f"HTTP错误：{response.status_code}")
                return None
                
        except httpx.TimeoutException:
            print("请求超时")
            return None
        except httpx.ConnectError:
            print("连接失败")
            return None
        except Exception as e:
            print(f"未知错误：{e}")
            return None
    
    # 使用示例
    data = safe_api_call("https://api.github.com/events")
    if data:
        print("请求成功！")
    else:
        print("请求失败")


# ===== 运行代码 =====
if __name__ == "__main__":
    print("=== 1. 基础错误处理 ===")
    basic_error_handling()
    
    print("\n=== 2. 不同错误的处理策略 ===")
    error_handling_strategies()
    
    print("\n=== 3. LLM错误处理 ===")
    result = llm_error_handling("Hello")
    print(result)
    
    print("\n=== 4. 重试装饰器 ===")
    result = call_with_retry()
    print(result)
    
    print("\n=== 5. 记住这个模板 ===")
    print("""
错误处理标准模板：

try:
    response = httpx.get(url, timeout=10)
    
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 401:
        # API Key错误
        return None
    elif response.status_code == 429:
        # 限流，等待后重试
        time.sleep(5)
        return retry()
    else:
        # 其他错误
        return None
        
except httpx.TimeoutException:
    # 超时处理
    return None
except httpx.ConnectError:
    # 连接错误
    return None
    """)