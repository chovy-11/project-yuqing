import requests
import logging
from bs4 import BeautifulSoup
import sys
import os

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('check_baidu_html')

def check_baidu_html(keyword="测试"):
    """获取百度搜索页面的HTML并保存，用于分析结构"""
    try:
        url = f"https://www.baidu.com/s?wd={keyword}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        logger.info(f"正在获取百度搜索页面: {url}")
        response = requests.get(url, headers=headers)
        response.encoding = 'utf-8'
        
        if response.status_code == 200:
            # 保存HTML到文件
            with open('baidu_html_sample.html', 'w', encoding='utf-8') as f:
                f.write(response.text)
            logger.info(f"百度搜索页面HTML已保存到 baidu_html_sample.html")
            
            # 简单分析页面结构
            soup = BeautifulSoup(response.text, 'html.parser')
            logger.info(f"页面标题: {soup.title.string if soup.title else '未找到'}")
            
            # 尝试查找搜索结果相关元素
            logger.info("\n=== 尝试查找搜索结果相关元素 ===")
            
            # 查找id包含"content_left"的div（百度搜索结果通常在这个div里）
            content_left = soup.find('div', id='content_left')
            if content_left:
                logger.info(f"找到id='content_left'的div，包含 {len(content_left.find_all('div'))} 个子div")
                
                # 查找class包含"result"的div（百度搜索结果条目通常有这个class）
                result_divs = content_left.find_all('div', class_=lambda x: x and 'result' in x)
                logger.info(f"在content_left中找到 {len(result_divs)} 个class包含'result'的div")
                
                # 查看前几个结果的结构
                for i, div in enumerate(result_divs[:3]):
                    logger.info(f"\n结果 {i+1} 的HTML结构（前200字符）:")
                    logger.info(str(div)[:200] + "...")
                    
                    # 尝试查找标题
                    title = div.find('h3') or div.find('a')
                    if title:
                        logger.info(f"结果 {i+1} 的标题: {title.text.strip()}")
            else:
                logger.warning("未找到id='content_left'的div")
                
            # 查找所有h3标签（标题可能在h3中）
            h3_tags = soup.find_all('h3')
            logger.info(f"\n页面中找到 {len(h3_tags)} 个h3标签")
            for i, h3 in enumerate(h3_tags[:5]):
                logger.info(f"h3标签 {i+1}: {h3.text.strip()}")
                
        else:
            logger.error(f"获取百度搜索页面失败，状态码: {response.status_code}")
            
    except Exception as e:
        logger.error(f"发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_baidu_html()