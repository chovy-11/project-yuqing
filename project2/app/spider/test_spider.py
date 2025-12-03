# -*- coding: utf-8 -*-
"""
测试数据抓取模块
"""
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.spider import BaiduSpider


def test_search_function():
    """测试搜索功能"""
    print("正在测试百度搜索爬虫...")
    
    try:
        # 创建爬虫实例
        spider = BaiduSpider()
        
        # 测试搜索
        test_keyword = "百度"
        print(f"\n搜索关键字: {test_keyword}")
        results = spider.search(test_keyword)
        
        # 打印结果统计
        print(f"\n搜索完成，共找到 {len(results)} 条结果")
        
        # 打印前5条结果的详细信息
        if results:
            print(f"\n前5条结果详情:")
            for i, result in enumerate(results[:5]):
                print(f"\n结果 {i+1}:")
                print(f"标题: {result['title']}")
                print(f"URL: {result['url']}")
                print(f"来源: {result['source']}")
                print(f"概要: {result['summary'][:100]}..." if result['summary'] else "概要: 无")
                print(f"封面: {result['cover']}" if result['cover'] else "封面: 无")
                
            # 验证字段完整性
            print(f"\n字段验证:")
            required_fields = ['title', 'summary', 'cover', 'url', 'source']
            all_fields_present = True
            for i, result in enumerate(results[:3]):
                missing_fields = [field for field in required_fields if field not in result]
                if missing_fields:
                    print(f"结果 {i+1} 缺少字段: {missing_fields}")
                    all_fields_present = False
                else:
                    print(f"结果 {i+1} 包含所有必要字段")
            
            if all_fields_present:
                print("\n✓ 所有测试结果均包含必要字段")
            else:
                print("\n✗ 部分结果缺少必要字段")
                
        else:
            print("\n没有找到任何结果")
            
        print(f"\n✓ 测试完成")
        return True
        
    except Exception as e:
        print(f"\n✗ 测试失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    test_search_function()
