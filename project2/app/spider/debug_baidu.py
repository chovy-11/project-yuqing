# -*- coding: utf-8 -*-
"""
百度搜索调试脚本
用于详细分析百度返回的页面内容
"""
import requests
from bs4 import BeautifulSoup
import logging
import time
import os

# 配置日志
logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('baidu_debug')

def debug_baidu_search(keyword="测试"):
    """调试百度搜索"""
    try:
        # 模拟真实浏览器的请求头
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Cache-Control': 'max-age=0',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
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
        
        # 先访问百度首页，获取更多Cookie
        logger.info("正在访问百度首页...")
        response = session.get("https://www.baidu.com", headers=headers, timeout=15)
        response.raise_for_status()
        logger.info(f"百度首页访问成功，状态码: {response.status_code}")
        
        # 现在进行搜索
        logger.info(f"\n正在搜索: {keyword}")
        search_url = f"https://www.baidu.com/s?wd={keyword}&ie=utf-8&tn=baiduhome_pg"
        response = session.get(search_url, headers=headers, timeout=15)
        response.raise_for_status()
        logger.info(f"搜索请求成功，状态码: {response.status_code}")
        
        # 保存完整的HTML内容
        timestamp = int(time.time())
        html_file = f'baidu_debug_{timestamp}.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(response.text)
        logger.info(f"完整HTML已保存到: {html_file}")
        
        # 分析页面
        soup = BeautifulSoup(response.text, 'html.parser')
        logger.info(f"\n=== 页面分析结果 ===")
        logger.info(f"页面标题: {soup.title.string if soup.title else '无'}")
        logger.info(f"页面编码: {response.encoding}")
        logger.info(f"页面大小: {len(response.text)} 字符")
        
        # 检查是否是安全验证页面
        if '百度安全验证' in response.text:
            logger.warning("⚠️  检测到百度安全验证页面")
        
        # 检查是否有框架
        frames = soup.find_all('frame')
        if frames:
            logger.info(f"找到 {len(frames)} 个frame标签:")
            for i, frame in enumerate(frames):
                logger.info(f"  Frame {i+1}: src={frame.get('src', '无')}")
        
        # 检查是否有脚本重定向
        scripts = soup.find_all('script')
        redirect_count = 0
        for script in scripts:
            if script.string and ('location.href' in script.string or 'window.location' in script.string):
                redirect_count += 1
                logger.info(f"找到重定向脚本: {script.string.strip()[:100]}...")
        if redirect_count > 0:
            logger.warning(f"⚠️  检测到 {redirect_count} 个可能的重定向脚本")
        
        # 检查主要的div容器
        logger.info("\n=== 页面主要div容器 ===")
        main_divs = soup.find_all('div', id=True)
        for div in main_divs:
            logger.info(f"  Div ID: {div['id']}, 类: {div.get('class', '无')}")
            
        # 检查body内容
        body = soup.body
        if body:
            logger.info(f"\n=== Body内容前300字符 ===")
            logger.info(body.text.strip()[:300] + "...")
        
        # 检查是否有搜索框（判断是否真的到了百度页面）
        search_form = soup.find('form', id='form')
        if search_form:
            logger.info("\n✅ 找到百度搜索表单")
        else:
            logger.warning("⚠️  未找到百度搜索表单")
            
        # 检查网络请求的Cookie
        logger.info(f"\n=== 会话Cookie信息 ===")
        for cookie_name, cookie_value in session.cookies.items():
            logger.info(f"  {cookie_name}: {cookie_value[:20]}...")
            
    except Exception as e:
        logger.error(f"调试过程中发生错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_baidu_search("测试")