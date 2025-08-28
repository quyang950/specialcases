#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
业务系统名称替换工具测试用例
"""

import unittest
from business_system_replacer import BusinessSystemReplacer


class TestBusinessSystemReplacer(unittest.TestCase):
    """业务系统名称替换器测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.replacer = BusinessSystemReplacer()
    
    def test_known_systems_replacement(self):
        """测试已知系统名称替换"""
        test_cases = [
            ("用户通过汇款系统进行转账", "用户通过【XXX】进行转账"),
            ("limitedserver服务异常", "【XXX】服务异常"),
            ("数据管理服务返回错误", "【XXX】返回错误"),
            ("应用监控-数据服务状态正常", "【XXX】状态正常"),
        ]
        
        for input_text, expected in test_cases:
            with self.subTest(input_text=input_text):
                result = self.replacer.replace_system_names(input_text)
                self.assertEqual(result, expected)
    
    def test_pattern_based_replacement(self):
        """测试基于模式的系统名称替换"""
        test_cases = [
            ("风控系统检测到异常", "【XXX】检测到异常"),
            ("订单服务响应超时", "【XXX】响应超时"),
            ("用户管理平台维护中", "【XXX】维护中"),
            ("消息中心发送通知", "【XXX】发送通知"),
            ("paymentserver连接失败", "【XXX】连接失败"),
            ("authservice验证通过", "【XXX】验证通过"),
            ("configcenter配置更新", "【XXX】配置更新"),
        ]
        
        for input_text, expected in test_cases:
            with self.subTest(input_text=input_text):
                result = self.replacer.replace_system_names(input_text)
                self.assertEqual(result, expected)
    
    def test_exclude_words(self):
        """测试排除词典功能"""
        test_cases = [
            ("操作系统版本检查", "操作系统版本检查"),  # 不应该被替换
            ("文件系统空间不足", "文件系统空间不足"),  # 不应该被替换
            ("数据库系统连接", "数据库系统连接"),      # 不应该被替换
            ("网络系统配置", "网络系统配置"),          # 不应该被替换
        ]
        
        for input_text, expected in test_cases:
            with self.subTest(input_text=input_text):
                result = self.replacer.replace_system_names(input_text)
                self.assertEqual(result, expected)
    
    def test_multiple_systems_in_text(self):
        """测试一段文本中包含多个系统名称"""
        input_text = "用户在汇款系统中发起转账，风控系统进行检查，然后调用limitedserver验证额度"
        expected = "用户在【XXX】中发起转账，【XXX】进行检查，然后调用【XXX】验证额度"
        
        result = self.replacer.replace_system_names(input_text)
        self.assertEqual(result, expected)
    
    def test_overlapping_matches(self):
        """测试重叠匹配的处理"""
        # 确保已知系统名称优先匹配
        input_text = "数据管理服务系统"
        result = self.replacer.replace_system_names(input_text)
        # 应该匹配"数据管理服务"（已知系统）
        self.assertEqual(result, "【XXX】系统")
    
    def test_case_insensitive_matching(self):
        """测试大小写不敏感匹配"""
        test_cases = [
            ("LIMITEDSERVER服务", "【XXX】服务"),
            ("LimitedServer服务", "【XXX】服务"),
            ("limitedSERVER服务", "【XXX】服务"),
        ]
        
        for input_text, expected in test_cases:
            with self.subTest(input_text=input_text):
                result = self.replacer.replace_system_names(input_text)
                self.assertEqual(result, expected)
    
    def test_analysis_functionality(self):
        """测试分析功能"""
        input_text = "汇款系统调用风控系统，然后汇款系统返回结果"
        analysis = self.replacer.analyze_text(input_text)
        
        self.assertEqual(analysis['total_systems_found'], 3)
        self.assertEqual(analysis['unique_systems'], 2)
        self.assertEqual(analysis['system_frequencies']['汇款系统'], 2)
        self.assertEqual(analysis['system_frequencies']['风控系统'], 1)
    
    def test_empty_text(self):
        """测试空文本处理"""
        result = self.replacer.replace_system_names("")
        self.assertEqual(result, "")
    
    def test_no_systems_in_text(self):
        """测试不包含系统名称的文本"""
        input_text = "用户登录成功，查看账户余额"
        result = self.replacer.replace_system_names(input_text)
        self.assertEqual(result, input_text)


def create_sample_test_files():
    """创建示例测试文件"""
    
    # 示例执行集用例1
    sample1 = """
执行集用例：用户转账流程测试

步骤1：用户登录汇款系统
步骤2：选择转账功能
步骤3：风控系统进行风险评估
步骤4：调用limitedserver检查转账额度
步骤5：数据管理服务记录交易信息
步骤6：应用监控-数据服务记录操作日志
步骤7：系统返回转账成功信息

预期结果：
- 汇款系统正常响应
- 风控系统通过验证
- limitedserver额度检查通过
- 数据管理服务记录完整
"""
    
    # 示例执行集用例2
    sample2 = """
执行集用例：订单处理异常场景

测试场景：订单服务异常处理
步骤1：用户提交订单到订单服务
步骤2：库存管理系统检查库存
步骤3：支付系统处理支付
步骤4：paymentgateway调用银行接口
步骤5：authservice验证用户身份
步骤6：消息中心发送通知
步骤7：监控平台记录异常日志

异常处理：
- 当订单服务不可用时，系统应该降级
- paymentgateway超时时需要重试
- authservice验证失败时返回错误码
"""
    
    # 示例执行集用例3
    sample3 = """
执行集用例：系统维护模式测试

维护场景：数据中心升级
步骤1：configcenter发布维护公告
步骤2：userplatform进入只读模式
步骤3：日志服务停止写入
步骤4：应用监控系统切换到备用节点
步骤5：数据库系统执行备份（注意：这是基础设施，不应替换）
步骤6：文件系统清理临时文件（注意：这是基础设施，不应替换）

验证点：
- configcenter配置生效
- userplatform功能受限
- 日志服务状态正确
- 操作系统稳定运行（注意：这是基础设施，不应替换）
"""
    
    with open('sample_testcase1.txt', 'w', encoding='utf-8') as f:
        f.write(sample1)
    
    with open('sample_testcase2.txt', 'w', encoding='utf-8') as f:
        f.write(sample2)
    
    with open('sample_testcase3.txt', 'w', encoding='utf-8') as f:
        f.write(sample3)
    
    print("示例测试文件已创建:")
    print("- sample_testcase1.txt")
    print("- sample_testcase2.txt") 
    print("- sample_testcase3.txt")


if __name__ == '__main__':
    # 创建示例文件
    create_sample_test_files()
    
    # 运行单元测试
    unittest.main()