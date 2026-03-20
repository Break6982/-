"""
知识同步脚本 - 新增知识后运行此脚本，再重启项目
"""
import os
import json
import sys

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.config import settings

def update_knowledge_base(new_knowledge: dict):
    """
    新增知识到知识库
    
    :param new_knowledge: 格式：{"知识点名称": {"definition": "...", "key_formula": "...", ...}}
    """
    # 1. 加载现有知识库
    knowledge_file = os.path.join(settings.KNOWLEDGE_BASE_PATH, "knowledge.json")
    
    if os.path.exists(knowledge_file):
        with open(knowledge_file, "r", encoding="utf-8") as f:
            knowledge_data = json.load(f)
    else:
        knowledge_data = {}
        os.makedirs(os.path.dirname(knowledge_file), exist_ok=True)
    
    # 2. 合并新知识
    knowledge_data.update(new_knowledge)
    
    # 3. 保存回文件
    with open(knowledge_file, "w", encoding="utf-8") as f:
        json.dump(knowledge_data, f, ensure_ascii=False, indent=2)
    
    # 4. 更新知识点列表
    knowledge_list = "\n".join(knowledge_data.keys())
    with open(settings.KNOWLEDGE_LIST_FILE, "w", encoding="utf-8") as f:
        f.write(knowledge_list)
    
    print(f"✅ 知识同步成功！新增 {len(new_knowledge)} 个知识点，共 {len(knowledge_data)} 个知识点")
    print("🔄 请重启项目以加载新知识")

# 示例：新增一个知识点
if __name__ == "__main__":
    example_knowledge = {
        "线性回归": {
            "definition": "线性回归是一种用于建模自变量和因变量之间线性关系的统计方法",
            "key_formula": "y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ + ε",
            "conditions": "自变量与因变量之间存在线性关系、误差项独立同分布、无多重共线性",
            "steps": ["数据收集", "数据预处理", "模型训练", "模型评估", "模型应用"],
            "code_example": "from sklearn.linear_model import LinearRegression\nmodel = LinearRegression()\nmodel.fit(X, y)"
        }
    }
    
    update_knowledge_base(example_knowledge)