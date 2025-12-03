# -*- coding: utf-8 -*-
"""
百度爬虫功能测试脚本
"""
import unittest
import json
from app import create_app
from app.spider.baidu_spider import BaiduSpider
import logging

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('baidu_spider_test')


class TestBaiduSpider(unittest.TestCase):
    """百度爬虫单元测试"""
    
    def setUp(self):
        """测试前的准备工作"""
        self.spider = BaiduSpider()
        
    def test_spider_initialization(self):
        """测试爬虫初始化"""
        self.assertIsInstance(self.spider, BaiduSpider)
        logger.info("✓ 爬虫初始化测试通过")
    
    def test_search_function(self):
        """测试搜索功能"""
        keyword = "测试"
        page = 1
        results = self.spider.search(keyword, page)
        
        # 验证结果格式
        self.assertIsInstance(results, list)
        
        logger.info(f"✓ 搜索功能测试通过，搜索 '{keyword}' 获取到 {len(results)} 条结果")
        
        # 如果有结果，验证结果结构
        if results:
            for result in results:
                self.assertIsInstance(result, dict)
                self.assertIn('title', result)
                self.assertIn('url', result)
                logger.info(f"  结果示例: {result['title']} -> {result['url']}")


class TestBaiduSpiderAPI(unittest.TestCase):
    """百度爬虫API端点测试"""
    
    def setUp(self):
        """测试前的准备工作"""
        # 创建测试应用
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()
        
        # 设置测试用户会话
        with self.client.session_transaction() as sess:
            sess['user_id'] = 1  # 假设测试用户ID为1
            sess['username'] = 'test_user'
    
    def tearDown(self):
        """测试后的清理工作"""
        self.app_context.pop()
    
    def test_search_api(self):
        """测试搜索API端点"""
        keyword = "测试"
        page = 1
        
        response = self.client.post('/api/v1/search', 
                                  data=json.dumps({'keyword': keyword, 'page': page}),
                                  content_type='application/json')
        
        # 验证响应状态码
        self.assertEqual(response.status_code, 200)
        
        # 验证响应内容
        data = json.loads(response.data)
        self.assertEqual(data['success'], True)
        self.assertEqual(data['data']['keyword'], keyword)
        self.assertEqual(data['data']['page'], page)
        self.assertIsInstance(data['data']['results'], list)
        
        logger.info(f"✓ 搜索API测试通过，状态码: {response.status_code}")
        logger.info(f"  搜索关键词: {data['data']['keyword']}")
        logger.info(f"  返回结果数: {data['data']['total_results']}")


if __name__ == '__main__':
    """运行测试"""
    logger.info("=== 开始百度爬虫功能测试 ===")
    
    try:
        # 运行单元测试
        unittest.main(verbosity=2)
        logger.info("\n=== 所有测试通过！ ===")
    except Exception as e:
        logger.error(f"测试过程中发生错误: {str(e)}")
        logger.info("\n=== 测试失败 ===")