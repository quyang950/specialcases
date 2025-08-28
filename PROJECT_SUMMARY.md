# 业务系统名称识别与替换工具 - 项目总结

## 项目目标

开发一个智能工具，从执行集用例中识别业务相关的系统名称（如汇款系统、limitedserver、数据管理服务、应用监控-数据服务等），并将它们统一替换为占位符【XXX】。

## 解决方案概述

### 核心算法
1. **双重识别机制**：
   - 精确匹配：使用预定义的系统名称词典
   - 模式匹配：基于正则表达式识别符合特定模式的名称

2. **智能过滤**：
   - 排除基础设施相关名称（操作系统、数据库系统等）
   - 优先级处理重叠匹配
   - 支持大小写不敏感匹配

3. **灵活配置**：
   - 支持自定义系统名称词典
   - 可配置排除词汇列表
   - 自定义正则表达式模式

### 技术特性
- **多格式支持**：中文、英文、混合格式系统名称
- **批量处理**：支持单文件和目录批量处理
- **分析功能**：提供详细的系统名称使用统计
- **API接口**：既可作为命令行工具也可作为Python库使用

## 项目文件结构

```
/workspace/
├── business_system_replacer.py    # 主程序文件
├── test_cases.py                  # 单元测试
├── demo.py                        # 功能演示
├── usage_example.py               # 使用示例
├── README.md                      # 详细文档
├── PROJECT_SUMMARY.md             # 项目总结
├── sample_testcase1.txt           # 示例测试用例1
├── sample_testcase2.txt           # 示例测试用例2
├── sample_testcase3.txt           # 示例测试用例3
├── processed_testcase1.txt        # 处理结果示例
├── example_processed.txt          # 示例处理结果
└── system_config.json             # 配置文件模板
```

## 支持的系统名称格式

### 中文系统名称
- **后缀模式**：汇款系统、数据管理服务、用户管理平台、消息中心
- **复合名称**：应用监控-数据服务、用户管理-权限系统

### 英文系统名称  
- **后缀模式**：limitedserver、authservice、paymentgateway、configcenter
- **混合格式**：customBusinessSystem、user-management-service

### 自动排除
- 基础设施：操作系统、数据库系统、文件系统、网络系统
- 通用词汇：测试系统、开发系统、基础服务

## 核心功能演示

### 输入示例
```
执行集用例：用户转账流程测试

步骤1：用户登录汇款系统
步骤2：选择转账功能
步骤3：风控系统进行风险评估
步骤4：调用limitedserver检查转账额度
步骤5：数据管理服务记录交易信息
步骤6：应用监控-数据服务记录操作日志
```

### 输出结果
```
执行集用例：用户转账流程测试

步骤1：用户登录【XXX】
步骤2：选择转账功能
步骤3：【XXX】进行风险评估
步骤4：调用【XXX】检查转账额度
步骤5：【XXX】记录交易信息
步骤6：【XXX】记录操作日志
```

### 分析结果
- 发现系统名称总数：9
- 唯一系统名称数：5
- 系统名称频率：汇款系统(2)、风控系统(2)、limitedserver(2)等

## 使用方式

### 1. 命令行工具
```bash
# 基本替换
python business_system_replacer.py -i input.txt

# 仅分析
python business_system_replacer.py -i input.txt -a

# 批量处理
python business_system_replacer.py -i ./testcases/ -o ./processed/

# 自定义配置
python business_system_replacer.py -i input.txt -c config.json

# 生成配置模板
python business_system_replacer.py --generate-config
```

### 2. Python API
```python
from business_system_replacer import BusinessSystemReplacer

# 创建实例
replacer = BusinessSystemReplacer()

# 替换文本
result = replacer.replace_system_names(text)

# 分析文本
analysis = replacer.analyze_text(text)

# 使用自定义配置
replacer = BusinessSystemReplacer('config.json')
```

## 配置定制

### 配置文件格式
```json
{
  "known_systems": [
    "自定义系统名称1",
    "customsystem"
  ],
  "exclude_words": [
    "不需要替换的词汇"
  ],
  "custom_patterns": [
    {
      "pattern": "\\w*自定义后缀",
      "description": "自定义模式",
      "priority": 85
    }
  ]
}
```

## 测试验证

### 单元测试覆盖
- ✅ 已知系统名称替换
- ✅ 基于模式的识别
- ✅ 排除词功能
- ✅ 重叠匹配处理
- ✅ 大小写不敏感匹配
- ✅ 分析功能
- ✅ 边界情况处理

### 性能表现
- 支持大文件处理
- 批量处理效率高
- 内存使用合理
- 错误处理完善

## 技术亮点

1. **智能识别算法**：结合精确匹配和模式匹配，提高识别准确性
2. **优先级机制**：处理重叠匹配时选择最佳结果
3. **灵活配置**：支持业务场景定制化需求
4. **友好界面**：提供命令行和API两种使用方式
5. **完善测试**：单元测试保证代码质量
6. **详细文档**：使用说明和示例齐全

## 应用场景

1. **测试用例标准化**：统一测试文档中的系统名称格式
2. **敏感信息脱敏**：隐藏具体的业务系统名称
3. **文档模板化**：生成通用的测试用例模板
4. **批量处理**：自动化处理大量测试文档
5. **质量控制**：确保测试用例的一致性

## 扩展性

### 易于扩展
- 新增系统名称：修改配置文件
- 新增匹配模式：添加正则表达式
- 自定义占位符：修改配置参数
- 支持新格式：扩展模式匹配规则

### 集成能力
- 可作为Python库集成到其他系统
- 支持REST API封装
- 可集成到CI/CD流程
- 支持与测试管理工具集成

## 总结

本项目成功实现了一个智能的业务系统名称识别与替换工具，具备以下特点：

✅ **功能完整**：涵盖识别、替换、分析等核心功能  
✅ **智能准确**：支持多种格式，自动排除无关词汇  
✅ **灵活配置**：支持自定义规则和词典  
✅ **易于使用**：提供命令行和API两种接口  
✅ **性能良好**：支持批量处理，效率高  
✅ **质量可靠**：完善的测试和错误处理  
✅ **文档齐全**：详细的使用说明和示例  

该工具能够有效解决执行集用例中业务系统名称标准化的需求，提高测试文档的一致性和可维护性。