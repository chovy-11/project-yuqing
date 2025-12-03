# -*- coding: utf-8 -*-
"""
百度搜索爬虫
用于从百度搜索结果中提取数据
"""
import requests
from bs4 import BeautifulSoup
import urllib.parse
import logging
from datetime import datetime
import time
import random
import os

# 配置日志
log_dir = 'logs'
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    filename=f'logs/spider_{datetime.now().strftime("%Y%m%d")}.log')
logger = logging.getLogger('baidu_spider')

class BaiduSpider:
    """百度搜索爬虫类"""
    
    def __init__(self):
        """初始化爬虫"""
        self.session = requests.Session()
        # 改进的请求头，更像真实浏览器
        self.headers = {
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
        
        # 添加Cookie支持
        self._setup_cookies()
        
        # 请求间隔时间（秒）
        self.request_interval = random.uniform(2, 5)
    
    def _setup_cookies(self):
        """设置初始Cookie"""
        # 添加一些常见的Cookie，模拟真实用户会话
        cookies = {
            'BIDUPSID': '1234567890ABCDEF1234567890ABCDEF',
            'PSTM': str(int(time.time())),
            'BD_UPN': '123456',
            'BAIDUID': '1234567890ABCDEF1234567890ABCDEF:FG=1',
        }
        self.session.cookies.update(cookies)
        
    def search(self, keyword, page=1):
        """
        搜索指定关键字
        
        Args:
            keyword: 搜索关键字
            page: 页码
            
        Returns:
            list: 搜索结果列表，每个结果包含title, summary, cover, url, source字段
        """
        try:
            logger.info(f"开始搜索: {keyword}, 页码: {page}")
            
            # 构建搜索URL
            encoded_keyword = urllib.parse.quote(keyword)
            # 使用更简洁的URL格式，减少不必要的参数
            url = f"https://www.baidu.com/s?wd={encoded_keyword}&ie=utf-8&tn=baiduhome_pg"
            
            # 如果是多页搜索，添加page参数
            if page > 1:
                url += f"&pn={((page - 1) * 10)}"
            
            # 发送请求
            response = self.session.get(url, headers=self.headers, timeout=15)
            response.raise_for_status()  # 检查HTTP错误
            
            logger.info(f"搜索成功: {keyword}, 状态码: {response.status_code}")
            
            # 使用response.text自动处理解压缩，避免Brotli压缩导致的乱码问题
            html = response.text
            
            # 检查是否遇到安全验证
            if '百度安全验证' in html:
                logger.warning(f"搜索遇到百度安全验证: {keyword}")
                # 保存验证页面以便分析
                with open(f'baidu_verify_{int(time.time())}.html', 'w', encoding='utf-8') as f:
                    f.write(html)
                # 返回空结果
                return []
            
            # 解析响应
            results = self._parse_search_results(html)
            logger.info(f"解析完成: {keyword}, 提取到 {len(results)} 条结果")
            
            # 请求间隔
            time.sleep(self.request_interval)
            
            return results
            
        except requests.RequestException as e:
            logger.error(f"搜索请求失败: {keyword}, 错误: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"搜索过程中发生错误: {keyword}, 错误: {str(e)}")
            raise
    
    def _parse_search_results(self, html):
        """
        解析搜索结果HTML
        
        Args:
            html: 搜索结果HTML
            
        Returns:
            list: 解析后的搜索结果
        """
        results = []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            
            # 查找搜索结果容器
            content_left = soup.find('div', id='content_left')
            if not content_left:
                logger.warning("未找到搜索结果容器 div#content_left")
                return results
            
            # 查找所有搜索结果项
            # 百度搜索结果的class可能是'result', 'c-container', 't'等
            result_items = content_left.find_all(['div'], 
                                              class_=lambda x: x and ('result' in x or 'c-container' in x), 
                                              limit=20)
            
            logger.info(f"找到 {len(result_items)} 个搜索结果项")
            
            for item in result_items:
                try:
                    # 提取标题
                    title_tag = item.find('h3')
                    title = title_tag.text.strip() if title_tag else ''
                    
                    # 提取URL
                    url_tag = title_tag.find('a') if title_tag else None
                    url = url_tag['href'] if url_tag and 'href' in url_tag.attrs else ''
                    
                    if not url or not title:
                        continue
                    
                    # 提取来源
                    source = ''
                    # 来源可能在class为'c-showurl'的a或span标签中
                    source_tag = item.find(['a', 'span'], class_='c-showurl')
                    if source_tag:
                        source = source_tag.text.strip()
                    else:
                        # 或者在class为't'的span标签中
                        source_tag = item.find('span', class_='t')
                        if source_tag:
                            source = source_tag.text.strip()
                    
                    # 提取概要
                    summary = ''
                    # 概要可能在class为'c-abstract'或'abstract'的div中
                    summary_tag = item.find('div', class_=['c-abstract', 'abstract'])
                    if summary_tag:
                        summary = summary_tag.text.strip()
                    else:
                        # 或者在class为'content-right_8Zs40'的div中
                        summary_tag = item.find('div', class_='content-right_8Zs40')
                        if summary_tag:
                            summary = summary_tag.text.strip()
                    
                    # 提取封面图片
                    cover = ''
                    img_tag = item.find('img')
                    if img_tag:
                        if 'src' in img_tag.attrs and img_tag['src']:
                            cover = img_tag['src']
                        elif 'data-src' in img_tag.attrs and img_tag['data-src']:
                            cover = img_tag['data-src']
                    
                    # 构建结果
                    result = {
                        'title': title,
                        'summary': summary,
                        'cover': cover,
                        'url': url,
                        'source': source
                    }
                    results.append(result)
                    logger.debug(f"提取到结果: {title[:30]}...")
                    
                except Exception as e:
                    logger.error(f"解析单个结果失败: {str(e)}")
                    continue
            
        except Exception as e:
            logger.error(f"解析搜索结果失败: {str(e)}")
            raise
        
        return results

if __name__ == "__main__":
    # 测试代码
    spider = BaiduSpider()
    try:
        results = spider.search("可替换的关键字")
        print(f"搜索结果数量: {len(results)}")
        for i, result in enumerate(results[:3]):  # 只打印前3个结果
            print(f"\n结果 {i+1}:")
            print(f"标题: {result['title']}")
            print(f"概要: {result['summary']}")
            print(f"封面: {result['cover']}")
            print(f"URL: {result['url']}")
            print(f"来源: {result['source']}")
    except Exception as e:
        print(f"测试失败: {str(e)}")
