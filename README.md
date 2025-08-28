# 业务系统名称识别与替换工具

多种书写格式-识别要替换的特定名称

## 项目概述

这是一个专门用于识别和替换执行集用例中业务系统名称的工具。它能够从各式各样的执行集用例中智能识别出业务相关的系统名称（如汇款系统、limitedserver、数据管理服务、应用监控-数据服务等），并将它们统一替换为占位符【XXX】。

## 主要特性

- **智能识别**：支持多种业务系统名称格式的自动识别
- **模式匹配**：基于正则表达式的灵活模式匹配
- **排除机制**：自动排除基础设施相关的系统名称（如操作系统、数据库系统等）
- **优先级处理**：处理重叠匹配时按优先级选择最佳匹配
- **自定义配置**：支持自定义系统名称词典和匹配模式
- **批量处理**：支持单文件和批量文件处理
- **分析功能**：提供文本分析功能，统计系统名称使用情况

## 支持的系统名称格式

### 中文系统名称
- 以"系统"结尾：汇款系统、风控系统、用户管理系统
- 以"服务"结尾：数据管理服务、订单服务、日志服务
- 以"平台"结尾：用户管理平台、监控平台
- 以"中心"结尾：消息中心、数据中心、配置中心
- 复合名称：应用监控-数据服务、用户管理-权限系统

### 英文系统名称
- 以"server"结尾：limitedserver、authserver、paymentserver
- 以"service"结尾：authservice、paymentservice、userservice
- 以"system"结尾：paymentsystem、ordersystem
- 以"platform"结尾：userplatform、paymentplatform
- 以"gateway"结尾：paymentgateway、apigateway
- 以"center"结尾：configcenter、datacenter

### 混合格式
- 中英文混合：configcenter配置中心
- 带连字符：user-management-service

## 安装和使用

### 环境要求
- Python 3.6+
- 无额外依赖

### 基本使用

1. **单文件处理**
```bash
# 基本替换
python business_system_replacer.py -i sample_testcase1.txt

# 仅分析不替换
python business_system_replacer.py -i sample_testcase1.txt -a

# 指定输出文件
python business_system_replacer.py -i input.txt -o output.txt
```

2. **批量处理**
```bash
# 处理目录下所有文本文件
python business_system_replacer.py -i ./testcases/ -o ./processed/

# 分析目录下所有文件
python business_system_replacer.py -i ./testcases/ -a
```

3. **使用自定义配置**
```bash
# 生成配置文件模板
python business_system_replacer.py --generate-config

# 使用自定义配置
python business_system_replacer.py -i input.txt -c system_config.json
```

### Python API使用

```python
from business_system_replacer import BusinessSystemReplacer

# 创建替换器实例
replacer = BusinessSystemReplacer()

# 替换文本中的系统名称
text = "用户通过汇款系统进行转账，风控系统进行检查"
result = replacer.replace_system_names(text)
print(result)  # 输出: 用户通过【XXX】进行转账，【XXX】进行检查

# 分析文本
analysis = replacer.analyze_text(text)
print(analysis)

# 使用自定义配置
replacer = BusinessSystemReplacer('custom_config.json')
```

## 自定义配置

### 配置文件格式

```json
{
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
```

### 配置项说明

- **known_systems**: 已知的业务系统名称列表，会进行精确匹配
- **exclude_words**: 排除词汇列表，这些词汇不会被替换
- **custom_patterns**: 自定义正则表达式模式
  - pattern: 正则表达式模式
  - description: 模式描述
  - priority: 匹配优先级（0-100，数字越大优先级越高）

## 示例

### 输入文本
```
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
```

### 输出文本
```
执行集用例：用户转账流程测试

步骤1：用户登录【XXX】
步骤2：选择转账功能
步骤3：【XXX】进行风险评估  
步骤4：调用【XXX】检查转账额度
步骤5：【XXX】记录交易信息
步骤6：【XXX】记录操作日志
步骤7：系统返回转账成功信息

预期结果：
- 【XXX】正常响应
- 【XXX】通过验证
- 【XXX】额度检查通过
- 【XXX】记录完整
```

## 测试和演示

### 运行测试
```bash
# 运行单元测试
python test_cases.py

# 运行演示程序
python demo.py
```

### 测试文件
项目包含以下测试文件：
- `test_cases.py`: 单元测试用例
- `demo.py`: 功能演示脚本
- `sample_testcase1.txt`: 示例测试用例1
- `sample_testcase2.txt`: 示例测试用例2  
- `sample_testcase3.txt`: 示例测试用例3

## 文件结构

```
.
├── business_system_replacer.py  # 主程序文件
├── test_cases.py               # 测试用例
├── demo.py                     # 演示脚本
├── README.md                   # 使用说明
├── sample_testcase1.txt        # 示例文件1
├── sample_testcase2.txt        # 示例文件2
├── sample_testcase3.txt        # 示例文件3
└── system_config.json          # 配置文件模板（生成后）
```

## 技术原理

### 识别算法
1. **精确匹配**: 使用预定义的系统名称词典进行精确匹配
2. **模式匹配**: 基于正则表达式识别符合特定模式的系统名称
3. **优先级处理**: 处理重叠匹配时选择优先级最高的匹配
4. **排除过滤**: 自动排除基础设施相关的词汇

### 匹配优先级
- 精确匹配 (已知系统): 100
- 复合名称模式: 95  
- 基本后缀模式: 80-90
- 英文后缀模式: 75-85

### 支持的文件格式
- .txt (文本文件)
- .md (Markdown文件)
- .json (JSON文件)
- .xml (XML文件)
- .csv (CSV文件)

## 注意事项

1. **编码**: 所有文件默认使用UTF-8编码
2. **备份**: 建议在批量处理前备份原文件
3. **基础设施**: 工具会自动排除操作系统、数据库系统等基础设施名称
4. **大小写**: 支持大小写不敏感匹配
5. **性能**: 对于大文件建议使用批量处理模式

## 扩展和定制

### 添加新的系统名称
1. 编辑配置文件的`known_systems`部分
2. 或者在代码中修改`self.known_systems`集合

### 添加新的匹配模式
1. 在配置文件中添加`custom_patterns`
2. 或者在代码中修改`self.system_patterns`列表

### 修改占位符
修改`self.placeholder`变量的值

## 故障排除

### 常见问题
1. **编码错误**: 确保文件使用UTF-8编码
2. **权限问题**: 确保有文件读写权限
3. **配置错误**: 检查配置文件JSON格式是否正确
4. **正则表达式错误**: 检查自定义模式的正则表达式语法

### 调试技巧
1. 使用`-a`参数先分析文本
2. 检查分析结果中的系统名称识别情况
3. 逐步添加自定义配置进行测试

## 许可证

[许可证信息]

## 贡献

欢迎提交Issue和Pull Request来改进这个工具。