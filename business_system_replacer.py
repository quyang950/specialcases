#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
业务系统名称识别与替换工具

从执行集用例中识别业务相关的系统名称，并将其替换为统一占位符【XXX】

特性：
1. 支持多种业务系统名称格式识别
2. 智能区分业务系统名称和普通词汇
3. 保持原文格式不变
4. 支持自定义系统名称词典扩展
"""

import re
import json
import os
from typing import List, Dict, Set, Tuple, Optional
from dataclasses import dataclass


@dataclass
class SystemNamePattern:
    """系统名称模式定义"""
    pattern: str
    description: str
    priority: int  # 优先级，数字越大优先级越高


class BusinessSystemReplacer:
    """业务系统名称识别与替换器"""
    
    def __init__(self, config_file: Optional[str] = None):
        """
        初始化替换器
        
        Args:
            config_file: 配置文件路径，包含自定义系统名称词典
        """
        self.placeholder = "【XXX】"
        
        # 预定义的业务系统名称模式  
        self.system_patterns = [
            # 明确的系统名称后缀
            SystemNamePattern(r'\w+系统', '以"系统"结尾的名称', 90),
            SystemNamePattern(r'\w+服务', '以"服务"结尾的名称', 90),
            SystemNamePattern(r'\w+平台', '以"平台"结尾的名称', 90),
            SystemNamePattern(r'\w+中心', '以"中心"结尾的名称', 85),
            SystemNamePattern(r'\w+管理', '以"管理"结尾的名称', 80),
            SystemNamePattern(r'\w+监控', '以"监控"结尾的名称', 85),
            
            # 英文系统名称模式
            SystemNamePattern(r'[a-zA-Z]+server', '以server结尾的英文名称', 85),
            SystemNamePattern(r'[a-zA-Z]+service', '以service结尾的英文名称', 85),
            SystemNamePattern(r'[a-zA-Z]+system', '以system结尾的英文名称', 85),
            SystemNamePattern(r'[a-zA-Z]+platform', '以platform结尾的英文名称', 80),
            SystemNamePattern(r'[a-zA-Z]+gateway', '以gateway结尾的英文名称', 80),
            SystemNamePattern(r'[a-zA-Z]+center', '以center结尾的英文名称', 75),
            
            # 复合系统名称
            SystemNamePattern(r'\w+-\w+服务', '带连字符的服务名称', 95),
            SystemNamePattern(r'\w+-\w+系统', '带连字符的系统名称', 95),
            SystemNamePattern(r'\w+-\w+[a-zA-Z]+', '带连字符的英文名称', 85),
        ]
        
        # 已知的业务系统名称词典
        self.known_systems = {
            'limitedserver', '汇款系统', '数据管理服务', '应用监控-数据服务',
            '风控系统', '支付系统', '用户管理系统', '订单服务', '库存管理',
            'authservice', 'paymentgateway', 'userplatform', '消息中心',
            '日志服务', 'configcenter', '监控平台', '数据中心'
        }
        
        # 排除词典（非业务系统的常见词汇）
        self.exclude_words = {
            '操作系统', '文件系统', '数据库系统', '网络系统', '安全系统',
            'filesystem', 'database', 'network', 'security', 'operating',
            '测试系统', '开发系统', '调试系统', '编译系统',
            '基础服务', '公共服务', '通用服务', '系统服务',
            '微服务', '服务器', '客户端', '浏览器', '应用程序'
        }
        
        # 加载自定义配置
        if config_file and os.path.exists(config_file):
            self._load_config(config_file)
    
    def _load_config(self, config_file: str):
        """加载自定义配置文件"""
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            # 添加自定义已知系统名称
            if 'known_systems' in config:
                self.known_systems.update(config['known_systems'])
            
            # 添加自定义排除词汇
            if 'exclude_words' in config:
                self.exclude_words.update(config['exclude_words'])
            
            # 添加自定义模式
            if 'custom_patterns' in config:
                for pattern_config in config['custom_patterns']:
                    pattern = SystemNamePattern(
                        pattern_config['pattern'],
                        pattern_config.get('description', '自定义模式'),
                        pattern_config.get('priority', 70)
                    )
                    self.system_patterns.append(pattern)
                    
        except Exception as e:
            print(f"加载配置文件失败: {e}")
    
    def identify_system_names(self, text: str) -> List[Tuple[str, int, int]]:
        """
        识别文本中的业务系统名称
        
        Args:
            text: 待分析的文本
            
        Returns:
            List of (system_name, start_pos, end_pos)
        """
        candidates = []
        
        # 1. 使用已知系统名称词典进行精确匹配
        for system in self.known_systems:
            for match in re.finditer(re.escape(system), text, re.IGNORECASE):
                candidates.append((match.group(), match.start(), match.end(), 100))
        
        # 2. 使用模式匹配识别潜在的系统名称
        for pattern in self.system_patterns:
            for match in re.finditer(pattern.pattern, text):
                matched_text = match.group()
                start_pos = match.start()
                end_pos = match.end()
                
                # 检查是否在排除词典中
                if matched_text.lower() not in self.exclude_words:
                    candidates.append((matched_text, start_pos, end_pos, pattern.priority))
        
        # 3. 去重和优先级排序
        # 按位置排序，对于重叠区域选择优先级最高且长度最短的
        candidates.sort(key=lambda x: (x[1], -x[3], x[2]-x[1]))  # 按start位置升序，优先级降序，长度升序
        
        result = []
        used_positions = set()
        
        for name, start, end, priority in candidates:
            # 检查是否与已选择的位置重叠
            overlap = False
            for used_start, used_end in used_positions:
                if start < used_end and end > used_start:
                    # 有重叠，检查是否应该替换
                    if priority > 95:  # 已知系统名称或高优先级模式
                        # 移除被重叠的项目
                        result = [(n, s, e) for n, s, e in result if not (s < end and e > start)]
                        used_positions = {(s, e) for n, s, e in result}
                        overlap = False
                        break
                    else:
                        overlap = True
                        break
            
            if not overlap:
                result.append((name, start, end))
                used_positions.add((start, end))
        
        return result
    
    def replace_system_names(self, text: str, preserve_format: bool = True) -> str:
        """
        替换文本中的业务系统名称
        
        Args:
            text: 原始文本
            preserve_format: 是否保持原始格式
            
        Returns:
            替换后的文本
        """
        system_names = self.identify_system_names(text)
        
        if not system_names:
            return text
        
        # 从后往前替换，避免位置偏移
        system_names.sort(key=lambda x: x[1], reverse=True)
        
        result = text
        for name, start, end in system_names:
            result = result[:start] + self.placeholder + result[end:]
        
        return result
    
    def analyze_text(self, text: str) -> Dict:
        """
        分析文本中的系统名称使用情况
        
        Args:
            text: 待分析的文本
            
        Returns:
            分析结果字典
        """
        system_names = self.identify_system_names(text)
        
        # 统计系统名称使用频率
        name_counts = {}
        for name, _, _ in system_names:
            name_counts[name] = name_counts.get(name, 0) + 1
        
        return {
            'total_systems_found': len(system_names),
            'unique_systems': len(name_counts),
            'system_frequencies': name_counts,
            'system_details': [{'name': name, 'start': start, 'end': end} 
                             for name, start, end in system_names]
        }
    
    def batch_process_files(self, file_paths: List[str], output_dir: str = None) -> Dict:
        """
        批量处理多个文件
        
        Args:
            file_paths: 文件路径列表
            output_dir: 输出目录，如果为None则覆盖原文件
            
        Returns:
            处理结果统计
        """
        results = {
            'processed_files': 0,
            'total_replacements': 0,
            'errors': []
        }
        
        for file_path in file_paths:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # 分析原文本
                analysis = self.analyze_text(content)
                
                # 替换系统名称
                processed_content = self.replace_system_names(content)
                
                # 确定输出路径
                if output_dir:
                    os.makedirs(output_dir, exist_ok=True)
                    output_path = os.path.join(output_dir, os.path.basename(file_path))
                else:
                    output_path = file_path
                
                # 保存处理后的文件
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(processed_content)
                
                results['processed_files'] += 1
                results['total_replacements'] += analysis['total_systems_found']
                
            except Exception as e:
                results['errors'].append(f"{file_path}: {str(e)}")
        
        return results
    
    def generate_config_template(self, output_path: str = "system_config.json"):
        """生成配置文件模板"""
        template = {
            "known_systems": [
                "自定义系统名称1",
                "自定义系统名称2",
                "customsystem1",
                "customservice"
            ],
            "exclude_words": [
                "不需要替换的词汇1",
                "不需要替换的词汇2"
            ],
            "custom_patterns": [
                {
                    "pattern": "\\w*自定义后缀",
                    "description": "自定义模式描述",
                    "priority": 85
                }
            ]
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(template, f, ensure_ascii=False, indent=2)
        
        print(f"配置文件模板已生成: {output_path}")


def main():
    """主函数，提供命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='业务系统名称识别与替换工具')
    parser.add_argument('--input', '-i', help='输入文件或目录')
    parser.add_argument('--output', '-o', help='输出目录（可选，默认覆盖原文件）')
    parser.add_argument('--config', '-c', help='配置文件路径')
    parser.add_argument('--analyze', '-a', action='store_true', help='仅分析，不进行替换')
    parser.add_argument('--generate-config', action='store_true', help='生成配置文件模板')
    
    args = parser.parse_args()
    
    # 生成配置文件模板
    if args.generate_config:
        replacer = BusinessSystemReplacer()
        replacer.generate_config_template()
        return
    
    # 检查是否提供了输入文件
    if not args.input:
        parser.error("请提供输入文件或目录，或使用 --generate-config 生成配置模板")
    
    # 初始化替换器
    replacer = BusinessSystemReplacer(args.config)
    
    # 处理单个文件
    if os.path.isfile(args.input):
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if args.analyze:
            # 仅分析
            analysis = replacer.analyze_text(content)
            print("分析结果:")
            print(f"发现系统名称总数: {analysis['total_systems_found']}")
            print(f"唯一系统名称数: {analysis['unique_systems']}")
            print("系统名称频率:")
            for name, count in analysis['system_frequencies'].items():
                print(f"  {name}: {count}")
        else:
            # 执行替换
            processed_content = replacer.replace_system_names(content)
            
            output_path = args.output or args.input
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(processed_content)
            
            print(f"处理完成: {output_path}")
    
    # 处理目录
    elif os.path.isdir(args.input):
        # 查找所有文本文件
        file_paths = []
        for root, dirs, files in os.walk(args.input):
            for file in files:
                if file.endswith(('.txt', '.md', '.json', '.xml', '.csv')):
                    file_paths.append(os.path.join(root, file))
        
        if args.analyze:
            # 批量分析
            total_systems = 0
            all_frequencies = {}
            
            for file_path in file_paths:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                analysis = replacer.analyze_text(content)
                total_systems += analysis['total_systems_found']
                
                for name, count in analysis['system_frequencies'].items():
                    all_frequencies[name] = all_frequencies.get(name, 0) + count
            
            print(f"批量分析结果 (共{len(file_paths)}个文件):")
            print(f"发现系统名称总数: {total_systems}")
            print(f"唯一系统名称数: {len(all_frequencies)}")
            print("系统名称频率:")
            for name, count in sorted(all_frequencies.items(), key=lambda x: x[1], reverse=True):
                print(f"  {name}: {count}")
        else:
            # 批量替换
            results = replacer.batch_process_files(file_paths, args.output)
            print(f"批量处理完成:")
            print(f"处理文件数: {results['processed_files']}")
            print(f"总替换数: {results['total_replacements']}")
            
            if results['errors']:
                print("错误:")
                for error in results['errors']:
                    print(f"  {error}")


if __name__ == "__main__":
    main()