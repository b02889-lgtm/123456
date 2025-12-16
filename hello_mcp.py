# 这是通过MCP文件系统服务器创建的示例文件

def greet(name="用户"):
    """返回一个带有名字的友好问候"""
    return f"你好，{name}！这是MCP文件系统服务器的演示！"

def main():
    message = greet()
    print(message)
    message_with_name = greet("测试用户")
    print(message_with_name)
    print("MCP文件系统服务器功能测试成功！")

if __name__ == "__main__":
    main()
