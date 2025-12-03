# -*- coding: utf-8 -*-
"""
详细的百度搜索页面分析脚本
"""
import requests
import time
import os
from bs4 import BeautifulSoup

# 创建日志目录
log_dir = "debug_logs"
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

def debug_baidu_search(keyword="测试"):
    """详细调试百度搜索页面结构"""
    # 模拟真实浏览器的请求头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Cache-Control': 'max-age=0',
    }
    
    # 创建会话
    session = requests.Session()
    
    # 添加Cookie
    cookies = {
        'BIDUPSID': '1234567890ABCDEF1234567890ABCDEF',
        'PSTM': str(int(time.time())),
        'BD_UPN': '123456',
        'BAIDUID': '1234567890ABCDEF1234567890ABCDEF:FG=1',
    }
    session.cookies.update(cookies)
    
    # 搜索
    search_url = f"https://www.baidu.com/s?wd={keyword}&ie=utf-8&tn=baiduhome_pg"
    response = session.get(search_url, headers=headers, timeout=15)
    response.raise_for_status()
    
    # 获取HTML内容
    html = response.text
    
    # 保存完整HTML
    timestamp = int(time.time())
    file_path = os.path.join(log_dir, f'baidu_search_detailed_{timestamp}.html')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"HTML文件已保存至: {file_path}")
    print(f"文件大小: {len(html)} 字符")
    
    # 解析HTML
    soup = BeautifulSoup(html, 'html.parser')
    
    # 检查页面标题
    print(f"\n页面标题: {soup.title.string if soup.title else '无'}")
    
    # 查找所有div标签及其id和class
    print("\n=== 页面主要结构分析 ===")
    divs = soup.find_all('div', limit=50)
    print(f"找到 {len(divs)} 个div标签")
    
    # 显示所有有id或class的div
    print("\n主要div结构:")
    for div in divs:
        div_id = div.get('id', '')
        div_class = div.get('class', '')
        if div_id or div_class:
            print(f"  <div id='{div_id}' class='{div_class}'>")
    
    # 查找所有可能的结果容器
    print("\n=== 搜索结果容器查找 ===")
    # 检查常见的结果容器
    common_containers = [
        ('div', 'id', 'content_left'),
        ('div', 'id', 'wrapper'),
        ('div', 'id', 'container'),
        ('div', 'class', 'result-list'),
        ('div', 'class', 'results'),
        ('ul', 'class', 'result-list'),
    ]
    
    for tag, attr, value in common_containers:
        elements = soup.find_all(tag, {attr: value})
        if elements:
            print(f"✓ 找到 {tag}标签，{attr}='{value}'，共 {len(elements)} 个")
        else:
            print(f"✗ 未找到 {tag}标签，{attr}='{value}'")
    
    # 查找所有h3标签（通常是搜索结果标题）
    print("\n=== 查找标题元素 ===")
    h3_tags = soup.find_all('h3', limit=20)
    print(f"找到 {len(h3_tags)} 个h3标签")
    if h3_tags:
        print("前5个h3标签内容:")
        for i, h3 in enumerate(h3_tags[:5]):
            print(f"  {i+1}. {h3.text.strip()}")
    
    # 查找所有链接
    print("\n=== 查找链接元素 ===")
    links = soup.find_all('a', href=True, limit=20)
    print(f"找到 {len(links)} 个链接")
    if links:
        print("前5个链接:")
        for i, link in enumerate(links[:5]):
            print(f"  {i+1}. {link.text.strip()} -> {link['href']}")
    
    # 检查是否有JavaScript重定向
    print("\n=== JavaScript检查 ===")
    script_tags = soup.find_all('script', limit=10)
    for i, script in enumerate(script_tags):
        content = script.string
        if content:
            if 'window.location' in content or 'redirect' in content:
                print(f"✓ 找到可能的重定向脚本")
                print(f"  脚本内容片段: {content[:100]}...")
                break
    
    # 检查是否有iframe
    print("\n=== Iframe检查 ===")
    iframes = soup.find_all('iframe')
    print(f"找到 {len(iframes)} 个iframe")
    if iframes:
        for iframe in iframes:
            print(f"  iframe src: {iframe.get('src', '无')}")

if __name__ == "__main__":
    debug_baidu_search("测试")