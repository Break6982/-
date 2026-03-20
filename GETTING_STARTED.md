# 快速入门指南

本指南将帮助您从GitHub仓库下载并运行数学建模智能体项目。

## 1. 克隆仓库

首先，从GitHub克隆仓库到您的本地计算机：

```bash
git clone https://github.com/Break6982/-.git
cd - 
```

## 2. 安装依赖

安装项目所需的依赖包：

```bash
pip install -r requirements.txt
```

## 3. 配置API密钥

1. 复制环境变量示例文件：
   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env` 文件，填写您的豆包大模型API密钥：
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

3. **获取API密钥**：
   - 访问 [火山引擎控制台](https://console.volcengine.com/)
   - 注册/登录账号
   - 进入 "AI 服务" -> "豆包大模型"
   - 创建API密钥并复制到 `.env` 文件中

## 4. 启动项目

运行Streamlit服务：

```bash
streamlit run main.py
```

## 5. 访问应用

启动成功后，在浏览器中访问：
- Local URL: http://localhost:8501
- Network URL: http://your-ip:8501

## 6. 基本使用

### 知识库查询
- 在搜索框中输入关键词，点击搜索按钮
- 在左侧搜索结果中选择知识点，右侧会显示详细信息
- 点击"批量导入知识点"可上传Markdown格式的知识点文件

### 智能体助手
- 选择"快速响应"、"均衡"或"深度思考"模式
- 在对话输入框中输入数学建模相关问题
- AI会基于本地知识库和大模型能力生成详细回答

## 7. 项目结构

```
MathModelingAgent/
├── data/                    # 数据存储目录
├── pages/                   # Streamlit页面
├── src/                     # 核心源代码
├── scripts/                 # 脚本目录
├── .env                     # 环境变量配置
├── .env.example             # 环境变量示例
├── main.py                  # 主入口文件
├── requirements.txt         # 依赖包
└── README.md                # 项目说明
```

## 8. 常见问题

### 导入知识点失败
- **原因**：Markdown格式不正确或文件编码问题
- **解决方案**：检查Markdown文件格式，确保符合要求

### AI不调用本地知识库
- **原因**：API密钥配置错误或网络问题
- **解决方案**：检查API密钥是否正确，确保网络连接正常

### 搜索结果为空
- **原因**：知识库中没有匹配的知识点
- **解决方案**：先导入相关知识点，再进行搜索

### 服务启动失败
- **原因**：依赖包安装不完整或端口被占用
- **解决方案**：重新安装依赖，确保端口8501未被占用

## 9. 技术支持

如有问题或建议，请联系项目维护者。

---

**© 2026 数学建模智能体 | 第三十七届星火杯科技创新竞赛参赛作品**