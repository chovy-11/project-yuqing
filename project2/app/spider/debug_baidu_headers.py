# -*- coding: utf-8 -*-
"""
百度搜索调试脚本 - 带响应头检查
"""
import requests
import logging
import time

# 配置日志
logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('baidu_headers_debug')

def debug_baidu_with_headers(keyword="测试"):
    """调试百度搜索，重点检查响应头"""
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
        
        logger.info("正在访问百度首页...")
        response = session.get("https://www.baidu.com", headers=headers, timeout=15)
        response.raise_for_status()
        
        logger.info(f"百度首页响应头:")
        for key, value in response.headers.items():
            logger.info(f"  {key}: {value}")
        
        logger.info(f"\n正在搜索: {keyword}")
        search_url = f"https://www.baidu.com/s?wd={keyword}&ie=utf-8&tn=baiduhome_pg"
        response = session.get(search_url, headers=headers, timeout=15, stream=True)
        response.raise_for_status()
        
        logger.info(f"搜索响应头:")
        for key, value in response.headers.items():
            logger.info(f"  {key}: {value}")
        
        # 检查内容编码
        logger.info(f"\n内容编码: {response.encoding}")
        logger.info(f"内容长度: {response.headers.get('Content-Length', '未知')}")
        logger.info(f"Content-Encoding: {response.headers.get('Content-Encoding', '无')}")
        
        # 读取内容
        content = response.content
        logger.info(f"原始内容长度: {len(content)} 字节")
        
        # 尝试解码
        try:
            decoded_content = content.decode('utf-8')
            logger.info(f"UTF-8解码成功")
            logger.info(f"解码后内容前200字符:")
            logger.info(decoded_content[:200] + "...")
        except UnicodeDecodeError:
            logger.warning("UTF-8解码失败")
            
            # 尝试其他编码
            encodings = ['gbk', 'gb2312', 'iso-8859-1', 'latin-1']
            for enc in encodings:
                try:
                    decoded_content = content.decode(enc)
                    logger.info(f"{enc}解码成功")
                    logger.info(f"解码后内容前200字符:")
                    logger.info(decoded_content[:200] + "...")
                    break
                except UnicodeDecodeError:
                    logger.info(f"{enc}解码失败")
        
    except Exception as e:
        logger.error(f"调试过程中发生错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_baidu_with_headers("测试")