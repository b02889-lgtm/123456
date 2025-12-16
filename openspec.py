#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OpenSpec - 简单的规格说明工具
"""
import sys
import json
from datetime import datetime

def main():
    print("=" * 50)
    print("OpenSpec v1.0.0")
    print("=" * 50)
    print()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "--help" or command == "-h":
            print("使用方法:")
            print("  openspec.exe [选项]")
            print()
            print("选项:")
            print("  --help, -h     显示帮助信息")
            print("  --version, -v  显示版本信息")
            print("  --info         显示系统信息")
            print()
            
        elif command == "--version" or command == "-v":
            print("OpenSpec 版本: 1.0.0")
            print("Python 版本:", sys.version)
            print()
            
        elif command == "--info":
            info = {
                "程序名称": "OpenSpec",
                "版本": "1.0.0",
                "运行时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Python版本": sys.version.split()[0],
                "平台": sys.platform
            }
            print("系统信息:")
            print(json.dumps(info, indent=2, ensure_ascii=False))
            print()
            
        else:
            print(f"未知命令: {command}")
            print("使用 --help 查看帮助信息")
            print()
    else:
        print("欢迎使用 OpenSpec！")
        print("这是一个规格说明管理工具。")
        print()
        print("使用 --help 查看可用命令")
        print()
    
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n程序被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"错误: {e}")
        sys.exit(1)