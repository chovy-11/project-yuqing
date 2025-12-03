# -*- coding: utf-8 -*-
"""
分析保存的百度HTML文件
"""
import re
import os
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('html_analyzer')

def analyze_baidu_html(html_file):
    """分析百度HTML文件"""
    try:
        logger.info(f"正在分析文件: {html_file}")
        
        # 读取文件内容
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        logger.info(f"文件大小: {len(content)} 字符")
        
        # 检查页面标题
        title_match = re.search(r'<title>(.*?)</title>', content, re.IGNORECASE | re.DOTALL)
        title = title_match.group(1).strip() if title_match else '无'
        logger.info(f"页面标题: {title}")
        
        # 检查是否是安全验证页面
        if '百度安全验证' in content:
            logger.warning("⚠️  检测到百度安全验证页面")
            
            # 查找安全验证相关的内容
            verify_div = re.search(r'<div[^>]*id="[^>]*verify[^>]*>(.*?)</div>', content, re.IGNORECASE | re.DOTALL)
            if verify_div:
                logger.info("安全验证div内容前200字符:")
                logger.info(verify_div.group(0)[:200] + "...")
        
        # 检查是否有JavaScript重定向
        redirect_patterns = [
            r'location\.href\s*=\s*["\'](.*?)["\']',
            r'window\.location\s*=\s*["\'](.*?)["\']',
            r'location\.replace\s*\(["\'](.*?)["\']\)',
            r'window\.location\.replace\s*\(["\'](.*?)["\']\)'
        ]
        
        for pattern in redirect_patterns:
            matches = re.findall(pattern, content)
            if matches:
                logger.info(f"找到重定向脚本 ({pattern}):")
                for match in matches[:3]:  # 只显示前3个
                    logger.info(f"  {match}")
        
        # 查找所有ID包含content的div
        content_divs = re.findall(r'<div[^>]*id=["\']([^"\']*content[^"\']*)["\']', content, re.IGNORECASE)
        if content_divs:
            logger.info("找到ID包含'content'的div:")
            for div_id in content_divs[:10]:  # 只显示前10个
                logger.info(f"  {div_id}")
        
        # 查找所有class包含result的div
        result_divs = re.findall(r'<div[^>]*class=["\']([^"\']*result[^"\']*)["\']', content, re.IGNORECASE)
        if result_divs:
            logger.info("找到class包含'result'的div:")
            for class_name in result_divs[:10]:  # 只显示前10个
                logger.info(f"  {class_name}")
        
        # 查找h3标签（可能包含标题）
        h3_tags = re.findall(r'<h3[^>]*>(.*?)</h3>', content, re.IGNORECASE | re.DOTALL)
        if h3_tags:
            logger.info(f"找到 {len(h3_tags)} 个h3标签")
            for i, h3 in enumerate(h3_tags[:5]):  # 只显示前5个
                # 移除HTML标签
                clean_h3 = re.sub(r'<[^>]*>', '', h3).strip()
                logger.info(f"  H3 {i+1}: {clean_h3[:100]}...")
        
        # 查找是否有iframe
        iframes = re.findall(r'<iframe[^>]*src=["\']([^"\']*)["\']', content, re.IGNORECASE)
        if iframes:
            logger.info(f"找到 {len(iframes)} 个iframe")
            for i, iframe in enumerate(iframes[:5]):  # 只显示前5个
                logger.info(f"  Iframe {i+1}: {iframe}")
        
        # 查找body的直接子div
        body_divs = re.findall(r'<body[^>]*>(.*?)<div[^>]*>(.*?)</div>', content, re.IGNORECASE | re.DOTALL)
        if body_divs and body_divs[0]:
            logger.info("Body的第一个div前300字符:")
            logger.info(body_divs[0][1][:300] + "...")
            
    except Exception as e:
        logger.error(f"分析文件时出错: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    # 分析最近的调试文件
    debug_files = sorted([f for f in os.listdir('.') if f.startswith('baidu_debug_') and f.endswith('.html')], reverse=True)
    if debug_files:
        analyze_baidu_html(debug_files[0])
    else:
        logger.error("未找到调试HTML文件")