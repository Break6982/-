from src.knowledge_base.db_manager import knowledge_db
import re

def import_knowledge_file(file_path):
    """从Markdown文件导入知识点"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # 解析标题
        title_match = re.search(r'^#\s+(.*)$', content, re.MULTILINE)
        title = title_match.group(1).strip() if title_match else "未命名"
        
        # 解析定义
        definition_match = re.search(r'^##\s+定义\s*$\n(.*?)^##', content, re.DOTALL | re.MULTILINE)
        definition = definition_match.group(1).strip() if definition_match else ""
        
        # 解析分类
        main_tag = "数学建模"
        difficulty = "INTERMEDIATE"
        sub_tags = ""
        
        category_match = re.search(r'^##\s+分类\s*$\n(.*?)^##', content, re.DOTALL | re.MULTILINE)
        if category_match:
            category_content = category_match.group(1)
            # 解析主分类
            main_tag_match = re.search(r'-\s*主分类:\s*(\w+)', category_content)
            if main_tag_match:
                main_tag = main_tag_match.group(1)
            # 解析难度
            difficulty_match = re.search(r'-\s*难度:\s*(\w+)', category_content)
            if difficulty_match:
                difficulty = difficulty_match.group(1)
            # 解析子标签
            sub_tags_match = re.search(r'-\s*子标签:\s*(.*)', category_content)
            if sub_tags_match:
                sub_tags = sub_tags_match.group(1)
        
        # 解析核心公式
        key_formulas_match = re.search(r'^##\s+核心公式\s*$\n(.*?)^##', content, re.DOTALL | re.MULTILINE)
        key_formulas = key_formulas_match.group(1).strip() if key_formulas_match else ""
        
        # 解析适用条件
        conditions_match = re.search(r'^##\s+适用条件\s*$\n(.*?)^##', content, re.DOTALL | re.MULTILINE)
        conditions = conditions_match.group(1).strip() if conditions_match else ""
        
        # 解析实现步骤
        steps_match = re.search(r'^##\s+实现步骤\s*$\n(.*?)^##', content, re.DOTALL | re.MULTILINE)
        steps = steps_match.group(1).strip() if steps_match else ""
        
        # 解析代码示例
        code_match = re.search(r'^##\s+代码示例\s*$\n```python\n(.*?)```', content, re.DOTALL | re.MULTILINE)
        code_example = code_match.group(1).strip() if code_match else ""
        
        # 插入数据库
        ok, msg = knowledge_db.insert(title, definition, main_tag, key_formulas, sub_tags)
        
        return {
            "success": ok,
            "message": msg,
            "results": {
                "total": 1,
                "success": 1 if ok else 0,
                "failed": 0 if ok else 1,
                "errors": [] if ok else [msg]
            }
        }
    except Exception as e:
        print(f"ERROR: 导入文件失败: {e}")
        return {
            "success": False,
            "message": f"❌ 导入失败: {str(e)}",
            "results": {
                "total": 1,
                "success": 0,
                "failed": 1,
                "errors": [str(e)]
            },
            "error_details": str(e)
        }
