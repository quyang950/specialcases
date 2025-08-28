#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
业务系统名称替换工具演示脚本
"""

from business_system_replacer import BusinessSystemReplacer
import json


def demo_basic_replacement():
    """演示基本替换功能"""
    print("=== 基本替换功能演示 ===")
    
    replacer = BusinessSystemReplacer()
    
    test_texts = [
        "用户通过汇款系统进行转账操作",
        "limitedserver检查用户额度限制",
        "数据管理服务返回查询结果",
        "应用监控-数据服务记录操作日志",
        "风控系统进行风险评估",
        "订单服务处理用户请求",
        "paymentgateway调用银行接口",
        "configcenter更新配置信息"
    ]
    
    for text in test_texts:
        result = replacer.replace_system_names(text)
        print(f"原文: {text}")
        print(f"替换后: {result}")
        print()


def demo_complex_text():
    """演示复杂文本处理"""
    print("=== 复杂文本处理演示 ===")
    
    replacer = BusinessSystemReplacer()
    
    complex_text = """
执行集用例：用户注册流程测试

测试步骤：
1. 用户访问用户管理平台注册页面
2. 填写注册信息并提交到userplatform
3. authservice验证用户信息的有效性
4. 风控系统进行注册风险评估
5. 数据管理服务将用户信息存储到数据库系统
6. 消息中心发送注册成功通知
7. 应用监控-数据服务记录用户注册日志
8. configcenter更新用户配置
9. 系统返回注册成功响应

预期结果：
- userplatform成功处理注册请求
- authservice验证通过
- 风控系统评估为低风险
- 数据管理服务存储成功
- 消息中心发送通知成功
- 应用监控-数据服务记录完整

注意：操作系统和文件系统的稳定性不在测试范围内。
"""
    
    print("原文:")
    print(complex_text)
    print("\n" + "="*50 + "\n")
    
    result = replacer.replace_system_names(complex_text)
    print("替换后:")
    print(result)
    
    # 显示分析结果
    analysis = replacer.analyze_text(complex_text)
    print("\n分析结果:")
    print(f"发现系统名称总数: {analysis['total_systems_found']}")
    print(f"唯一系统名称数: {analysis['unique_systems']}")
    print("系统名称详情:")
    for detail in analysis['system_details']:
        original_text = complex_text[detail['start']:detail['end']]
        print(f"  - {detail['name']} (位置: {detail['start']}-{detail['end']})")


def demo_analysis_only():
    """演示仅分析功能"""
    print("\n=== 文本分析功能演示 ===")
    
    replacer = BusinessSystemReplacer()
    
    analysis_text = """
在这个测试场景中，涉及以下业务系统：
汇款系统负责处理转账请求，风控系统进行风险评估，
limitedserver检查额度限制，数据管理服务存储交易记录，
应用监控-数据服务记录操作日志，paymentgateway处理支付，
authservice进行身份验证，消息中心发送通知，
订单服务处理订单，库存管理系统检查库存。

同时系统还会使用操作系统、数据库系统、文件系统等基础设施。
"""
    
    analysis = replacer.analyze_text(analysis_text)
    
    print("分析文本:")
    print(analysis_text)
    print("\n分析结果:")
    print(json.dumps(analysis, ensure_ascii=False, indent=2))


def demo_exclude_words():
    """演示排除词功能"""
    print("\n=== 排除词功能演示 ===")
    
    replacer = BusinessSystemReplacer()
    
    test_texts = [
        "操作系统版本为Linux",  # 不应被替换
        "数据库系统连接正常",    # 不应被替换
        "风控系统检测异常",      # 应该被替换
        "文件系统空间不足",      # 不应被替换
        "订单服务响应超时",      # 应该被替换
        "网络系统配置错误",      # 不应被替换
        "用户管理系统维护"       # 应该被替换
    ]
    
    print("排除词功能测试:")
    for text in test_texts:
        result = replacer.replace_system_names(text)
        replaced = result != text
        status = "已替换" if replaced else "未替换"
        print(f"{text} -> {result} ({status})")


def demo_custom_config():
    """演示自定义配置功能"""
    print("\n=== 自定义配置功能演示 ===")
    
    # 创建自定义配置
    custom_config = {
        "known_systems": [
            "自定义业务系统A",
            "customBusinessSystem",
            "特殊-监控-服务"
        ],
        "exclude_words": [
            "通用系统",
            "基础服务"
        ],
        "custom_patterns": [
            {
                "pattern": r"\w*模块",
                "description": "以模块结尾的名称",
                "priority": 80
            }
        ]
    }
    
    with open('demo_config.json', 'w', encoding='utf-8') as f:
        json.dump(custom_config, f, ensure_ascii=False, indent=2)
    
    # 使用自定义配置
    replacer = BusinessSystemReplacer('demo_config.json')
    
    test_texts = [
        "自定义业务系统A处理请求",
        "customBusinessSystem返回结果", 
        "特殊-监控-服务记录日志",
        "用户管理模块更新信息",
        "通用系统不应被替换",
        "基础服务保持原样"
    ]
    
    print("使用自定义配置的替换结果:")
    for text in test_texts:
        result = replacer.replace_system_names(text)
        print(f"{text} -> {result}")


def main():
    """主演示函数"""
    print("业务系统名称识别与替换工具演示")
    print("="*50)
    
    demo_basic_replacement()
    demo_complex_text()
    demo_analysis_only()
    demo_exclude_words()
    demo_custom_config()
    
    print("\n演示完成！")
    print("\n使用说明：")
    print("1. 基本用法：python business_system_replacer.py -i input.txt")
    print("2. 分析模式：python business_system_replacer.py -i input.txt -a")
    print("3. 自定义配置：python business_system_replacer.py -i input.txt -c config.json")
    print("4. 生成配置模板：python business_system_replacer.py --generate-config")


if __name__ == "__main__":
    main()