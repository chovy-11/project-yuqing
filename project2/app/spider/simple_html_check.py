# -*- coding: utf-8 -*-
"""
简单的HTML文件检查脚本
"""
import os

# 获取最新的调试HTML文件
debug_files = sorted([f for f in os.listdir('.') if f.startswith('baidu_debug_') and f.endswith('.html')], reverse=True)

if not debug_files:
    print("未找到调试HTML文件")
else:
    latest_file = debug_files[0]
    print(f"检查文件: {latest_file}")
    print(f"文件大小: {os.path.getsize(latest_file)} 字节")
    
    with open(latest_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print("\n=== 文件开头500字符 ===")
    print(content[:500])
    
    print("\n=== 文件结尾500字符 ===")
    print(content[-500:])
    
    print("\n=== 关键字检查 ===")
    keywords = ['百度安全验证', '验证码', '验证', 'security', 'verify', 'captcha']
    for keyword in keywords:
        if keyword in content:
            print(f"✓ 找到关键字: {keyword}")
        else:
            print(f"✗ 未找到关键字: {keyword}")
    
    # 检查是否有完整的HTML结构
    print("\n=== HTML结构检查 ===")
    if '<html' in content and '</html>' in content:
        print("✓ 找到完整的HTML结构")
    else:
        print("✗ 未找到完整的HTML结构")
    
    if '<head' in content and '</head>' in content:
        print("✓ 找到head部分")
    else:
        print("✗ 未找到完整的head部分")
    
    if '<body' in content and '</body>' in content:
        print("✓ 找到body部分")
    else:
        print("✗ 未找到完整的body部分")