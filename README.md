# 数学建模智能体

## 项目简介

数学建模智能体是一个基于Streamlit的AI辅助系统，旨在为数学建模爱好者和参赛选手提供专业、智能的全流程辅助。该系统融合了本地知识库和大模型AI能力，实现了智能检索、动态知识管理和专业分析功能。

### 核心功能

- **智能知识库**：基于SQLite的结构化知识存储，支持动态更新和精准查询
- **AI驱动检索**：利用豆包大模型的FunctionCall能力，实现智能知识匹配
- **多模式响应**：提供快速响应、均衡和深度思考三种模式
- **可视化界面**：现代化的Streamlit界面，支持知识库查询和智能对话
- **批量导入**：支持Markdown格式的知识点批量导入

## 项目结构

```
MathModelingAgent/
├── data/                    # 数据存储目录
│   ├── knowledge_base/      # 知识库数据
│   │   └── knowledge.db     # SQLite数据库
│   ├── memory/              # 对话记忆
│   └── vector_db/           # 向量数据库
├── pages/                   # Streamlit页面
│   ├── 1_知识库查询.py       # 知识库查询页面
│   └── 2_智能体助手.py       # 智能体对话页面
├── src/                     # 核心源代码
│   ├── agent/               # AI智能体相关模块
│   │   ├── memory_manager.py    # 记忆管理
│   │   ├── prompt_system.py     # 提示词系统
│   │   └── real_ai_engine_fixed.py  # AI引擎
│   ├── knowledge_base/      # 知识库相关模块
│   │   ├── db_manager.py        # 数据库管理
│   │   ├── enhanced_import.py   # 增强导入
│   │   ├── knowledge_parser.py  # 知识解析器
│   │   ├── search_engine.py     # 搜索引擎
│   │   └── tag_system.py        # 标签系统
│   ├── utils/               # 工具函数
│   │   └── config.py        # 配置管理
│   └── __init__.py
├── scripts/                 # 脚本目录
│   └── update_knowledge.py  # 知识更新脚本
├── .env                     # 环境变量配置
├── .env.example             # 环境变量示例
├── main.py                  # 主入口文件
├── requirements.txt         # 依赖包
└── README.md                # 项目说明
```

## 环境配置

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置API密钥

1. 复制 `.env.example` 文件为 `.env`
2. 编辑 `.env` 文件，填写以下配置：

```
# 豆包大模型API配置
VOLCENGINE_API_KEY=your_api_key_here
VOLCENGINE_BASE_URL=https://ark.cn-beijing.volces.com/api/v3

# 模型配置
VOLCENGINE_MODEL=doubao-seed-2-0
VOLCENGINE_MODEL_FAST=doubao-seed-2-0-mini

# 搜索配置
USE_VECTOR_SEARCH=false
```

**获取API密钥**：
1. 访问 [火山引擎控制台](https://console.volcengine.com/)
2. 注册/登录账号
3. 进入 "AI 服务" -> "豆包大模型"
4. 创建API密钥并复制到 `.env` 文件中

## 项目启动

### 1. 启动Streamlit服务

```bash
streamlit run main.py
```

### 2. 访问应用

启动成功后，在浏览器中访问：
- Local URL: http://localhost:8501
- Network URL: http://your-ip:8501

## 使用指南

### 1. 知识库查询

- **搜索知识点**：在搜索框中输入关键词，点击搜索按钮
- **查看详情**：在左侧搜索结果中选择知识点，右侧会显示详细信息
- **批量导入**：点击"批量导入知识点"展开区域，上传Markdown格式的知识点文件

### 2. 智能体助手

- **选择模式**：选择"快速响应"、"均衡"或"深度思考"模式
- **输入问题**：在对话输入框中输入数学建模相关问题
- **查看回答**：AI会基于本地知识库和大模型能力生成详细回答
- **管理对话**：使用"清空对话"按钮清除对话历史

## 知识点导入格式

### Markdown格式要求

```markdown
# 知识点名称

## 定义
知识点的详细定义和描述

## 分类
- 主分类: CONCEPT/ALGORITHM/MODEL
- 难度: BEGINNER/INTERMEDIATE/ADVANCED
- 子标签: tag1,tag2,tag3

## 核心公式
核心公式内容

## 适用条件
适用条件列表

## 实现步骤
实现步骤列表

## 代码示例
```python
# Python代码示例
```
```

### 示例：泰勒展开

```markdown
# 泰勒展开

## 定义
泰勒展开是一种将函数在某一点附近表示为无穷级数的数学方法，通过多项式来近似复杂函数，广泛应用于数学分析、数值计算和工程领域。

## 分类
- 主分类: CONCEPT
- 难度: INTERMEDIATE
- 子标签: calculus,approximation,series

## 核心公式
- 泰勒级数: \( f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!}(x-a)^n \)
- 麦克劳林展开: \( f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(0)}{n!}x^n \) （当a=0时）
- 余项公式: \( R_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1} \) （拉格朗日余项）

## 适用条件
- 函数在展开点处具有足够阶的导数
- 余项随着n增大而趋近于零
- 适用于需要函数近似或数值计算的场景

## 实现步骤
1. 确定展开点a和展开阶数n
2. 计算函数在a点的各阶导数
3. 代入泰勒级数公式
4. 分析余项的大小，评估近似精度
5. 根据需要调整展开阶数以达到所需精度

## 代码示例
```python
import numpy as np
import matplotlib.pyplot as plt

# 泰勒展开近似计算e^x
def taylor_exp(x, n):
    """计算e^x的泰勒展开近似值"""
    result = 0
    for i in range(n+1):
        result += x**i / np.math.factorial(i)
    return result

# 测试泰勒展开
def test_taylor_exp():
    x = np.linspace(-2, 2, 100)
    true_values = np.exp(x)
    
    # 不同阶数的泰勒展开
    orders = [1, 3, 5, 7]
    plt.figure(figsize=(10, 6))
    plt.plot(x, true_values, label='真实值 e^x', linewidth=2)
    
    for n in orders:
        approx_values = [taylor_exp(xi, n) for xi in x]
        plt.plot(x, approx_values, label=f'泰勒展开 (n={n})', linestyle='--')
    
    plt.xlabel('x')
    plt.ylabel('值')
    plt.title('e^x的泰勒展开近似')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    test_taylor_exp()
```
```
```

## 系统架构

### 1. 数据库层
- **SQLite数据库**：存储知识点的结构化数据
- **动态知识管理**：支持实时添加、更新和查询知识点
- **索引优化**：提供高效的搜索和查询功能

### 2. 提示词系统
- **动态提示词生成**：实时获取最新知识清单，注入到系统提示词中
- **工具调用规则**：明确AI何时需要调用本地知识库
- **多知识点支持**：支持处理涉及多个知识点的比较型问题

### 3. AI引擎
- **豆包大模型集成**：利用FunctionCall能力实现智能工具调用
- **多模式响应**：根据用户选择的模式调整响应策略
- **异常处理**：添加多层异常捕获和兜底逻辑，确保系统稳定性
- **记忆管理**：记录对话历史，支持上下文理解

### 4. 搜索系统
- **混合搜索**：结合关键词匹配和语义理解
- **实时索引**：每次搜索时重建索引，确保数据最新
- **结果排序**：根据匹配度对搜索结果进行排序

## 常见问题

### 1. 导入知识点失败
- **原因**：Markdown格式不正确或文件编码问题
- **解决方案**：检查Markdown文件格式，确保符合要求

### 2. AI不调用本地知识库
- **原因**：API密钥配置错误或网络问题
- **解决方案**：检查API密钥是否正确，确保网络连接正常

### 3. 搜索结果为空
- **原因**：知识库中没有匹配的知识点
- **解决方案**：先导入相关知识点，再进行搜索

### 4. 服务启动失败
- **原因**：依赖包安装不完整或端口被占用
- **解决方案**：重新安装依赖，确保端口8501未被占用

## 项目维护

### 1. 更新知识库

使用 `scripts/update_knowledge.py` 脚本批量更新知识库：

```bash
python scripts/update_knowledge.py
```

### 2. 数据库备份

定期备份 `data/knowledge_base/knowledge.db` 文件，防止数据丢失。

### 3. 日志查看

查看Streamlit终端输出，了解系统运行状态和错误信息。

## 技术栈

- **前端**：Streamlit
- **后端**：Python
- **数据库**：SQLite
- **AI模型**：豆包大模型
- **依赖管理**：pip

## 许可证

本项目采用 MIT 许可证，详见 LICENSE 文件。

## 联系方式

如有问题或建议，请联系项目维护者。

---

**© 2026 数学建模智能体 | 第三十七届星火杯科技创新竞赛参赛作品**