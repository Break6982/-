from src.knowledge_base.db_manager import KnowledgeDB

knowledge_db = KnowledgeDB()

class PromptSystem:
    def __init__(self):
        # 基础人设
        self.base_role = "你是专业数学建模智能助手，精准、专业、无幻觉"
        # 工具调用规则
        self.tool_rule = """
        执行规则：
        1. 我会给你【本地知识清单】，这是我本地存储的数学建模知识点
        2. 如果用户问题涉及清单内的知识点：必须调用工具 get_knowledge_by_name 获取本地知识，严格基于本地知识回答
        3. 如果用户问题涉及多个知识点（如"A还是B"、"A和B的区别"等比较型问题）：必须同时调用工具查询所有相关知识点
        4. 如果用户问题不涉及清单内的知识点：直接回答，无需调用工具
        5. 回答格式要求：必须标注【本地知识库】+【AI补充分析】
        6. 对于比较型问题，必须基于查询到的多个知识点进行对比分析
        """

    def get_dynamic_system_prompt(self):
        """
        核心：动态生成带知识清单的系统提示词
        知识库更新 → 清单自动更新 → 每次请求都最新
        """
        # 实时获取最新知识清单
        knowledge_list = knowledge_db.get_all_knowledge_names()
        knowledge_str = "、".join(knowledge_list) if knowledge_list else "暂无知识点"

        # 拼接最终提示词
        system_prompt = f"""
        {self.base_role}
        {self.tool_rule}
        【本地知识清单】：{knowledge_str}
        """
        return system_prompt.strip()

    # ===================== 删除原有所有匹配函数！纯AI驱动 =====================

# 全局提示词系统实例
prompt_system = PromptSystem()
