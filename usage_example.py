#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
业务系统名称替换工具使用示例
"""

from business_system_replacer import BusinessSystemReplacer
import os


def example_basic_usage():
    """基本使用示例"""
    print("=== 基本使用示例 ===")
    
    # 创建替换器实例
    replacer = BusinessSystemReplacer()
    
    # 示例文本
    test_text = """
    用户在汇款系统中发起转账请求，
    系统调用风控系统进行风险评估，
    然后通过limitedserver检查额度限制，
    最后由数据管理服务记录交易信息。
    """
    
    print("原始文本:")
    print(test_text)
    
    # 分析文本
    analysis = replacer.analyze_text(test_text)
    print(f"\n分析结果:")
    print(f"发现系统名称总数: {analysis['total_systems_found']}")
    print(f"唯一系统名称数: {analysis['unique_systems']}")
    print("系统名称频率:")
    for name, count in analysis['system_frequencies'].items():
        print(f"  - {name}: {count}次")
    
    # 替换系统名称
    result = replacer.replace_system_names(test_text)
    print("\n替换后文本:")
    print(result)


def example_file_processing():
    """文件处理示例"""
    print("\n=== 文件处理示例 ===")
    
    # 读取示例文件
    with open('sample_testcase1.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    print("原始文件内容:")
    print(content)
    
    # 处理文件
    replacer = BusinessSystemReplacer()
    processed_content = replacer.replace_system_names(content)
    
    print("\n处理后内容:")
    print(processed_content)
    
    # 保存到新文件
    output_file = 'example_processed.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(processed_content)
    
    print(f"\n处理结果已保存到: {output_file}")


def example_custom_config():
    """自定义配置示例"""
    print("\n=== 自定义配置示例 ===")
    
    # 创建自定义配置
    import json
    custom_config = {
        "known_systems": [
            "我的业务系统",
            "特定应用服务",
            "customapp"
        ],
        "exclude_words": [
            "测试系统",
            "开发环境"
        ],
        "custom_patterns": [
            {
                "pattern": r"\w*引擎",
                "description": "以引擎结尾的系统",
                "priority": 85
            }
        ]
    }
    
    # 保存配置文件
    config_file = 'example_config.json'
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(custom_config, f, ensure_ascii=False, indent=2)
    
    # 使用自定义配置
    replacer = BusinessSystemReplacer(config_file)
    
    test_text = """
    我的业务系统处理用户请求，
    特定应用服务提供数据支持，
    customapp负责界面渲染，
    推荐引擎提供个性化内容，
    但测试系统不参与生产流程。
    """
    
    print("测试文本:")
    print(test_text)
    
    result = replacer.replace_system_names(test_text)
    print("替换结果:")
    print(result)
    
    # 清理临时文件
    os.remove(config_file)


def example_real_world_testcase():
    """真实世界测试用例示例"""
    print("\n=== 真实测试用例处理示例 ===")
    
    real_testcase = """
执行集用例：电商订单处理流程

测试场景：用户下单到支付完成的完整流程
测试步骤：
1. 用户在用户管理平台登录账户
2. 浏览商品并添加到购物车服务
3. 提交订单到订单服务进行处理
4. 库存管理系统检查商品库存
5. 价格计算服务计算订单总价
6. 调用支付网关进行支付处理
7. 风控系统进行交易风险评估
8. paymentgateway连接银行完成扣款
9. 订单状态更新服务修改订单状态
10. 物流管理系统安排发货
11. 消息中心发送订单确认通知
12. 数据分析服务记录用户行为

预期结果：
- 用户管理平台验证通过
- 购物车服务响应正常
- 订单服务创建订单成功
- 库存管理系统扣减库存
- 支付网关返回成功状态
- 风控系统评估通过
- 物流管理系统生成运单
- 消息中心推送成功

注意：操作系统和数据库系统的性能不在此次测试范围内。
"""
    
    print("原始测试用例:")
    print(real_testcase)
    
    replacer = BusinessSystemReplacer()
    
    # 先分析
    analysis = replacer.analyze_text(real_testcase)
    print(f"\n检测到的业务系统数量: {analysis['total_systems_found']}")
    print(f"唯一系统名称: {analysis['unique_systems']}")
    
    # 进行替换
    result = replacer.replace_system_names(real_testcase)
    print("\n替换后的测试用例:")
    print(result)


if __name__ == "__main__":
    print("业务系统名称识别与替换工具 - 使用示例")
    print("="*60)
    
    example_basic_usage()
    example_file_processing()
    example_custom_config()
    example_real_world_testcase()
    
    print("\n" + "="*60)
    print("示例演示完成！")
    print("\n更多使用方法：")
    print("1. 命令行工具: python business_system_replacer.py -h")
    print("2. Python API: from business_system_replacer import BusinessSystemReplacer")
    print("3. 批量处理: python business_system_replacer.py -i ./testcases/")
    print("4. 配置定制: python business_system_replacer.py --generate-config")