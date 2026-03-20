from src.agent.prompt_system import PromptSystem
from src.knowledge_base.db_manager import KnowledgeDB
from src.agent.memory_manager import memory_manager
from src.utils.config import settings
import requests
import json

prompt_system = PromptSystem()
knowledge_db = KnowledgeDB()

class AIEngine:
    def __init__(self):
        self.api_key = settings.VOLCENGINE_API_KEY
        self.base_url = settings.VOLCENGINE_BASE_URL
        self.session = requests.Session()

    def _call_ai_with_tool(self, messages, mode="balanced"):
        """调用大模型 + 工具调用（兼容豆包FunctionCall）"""
        # 工具定义（固定）
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_knowledge_by_name",
                    "description": "根据知识点名称查询本地数学建模知识库",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string", "description": "知识点名称"}
                        },
                        "required": ["name"]
                    }
                }
            }
        ]

        try:
            url = f"{self.base_url}/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # 根据模式选择模型
            if mode == "balanced":
                model = settings.VOLCENGINE_MODEL_FAST
            else:
                model = settings.VOLCENGINE_MODEL
                
            payload = {
                "model": model,
                "messages": messages,
                "tools": tools,
                "tool_choice": "auto"  # AI自主决定是否调用工具
            }
            
            response = self.session.post(url, headers=headers, json=payload, timeout=30)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"ERROR: 工具调用失败: {e}")
            return None

    def generate_response(self, query: str, mode="balanced", session_id="default"):
        """终极响应生成：AI驱动 + 工具调用 + 本地知识"""
        # 1. 问候语处理（保留）
        greetings = ["你好", "您好", "哈喽", "hi", "hello"]
        if any(g in query.lower() for g in greetings):
            res = "你好！我是数学建模智能助手，很高兴为你服务~"
            memory_manager.add_message(session_id, "assistant", res)
            return res

        # 2. 本地模式（保留原有逻辑）
        if mode == "local":
            results = knowledge_db.search(query)
            if results:
                content = "\n".join([f"- {i['name']}：{i['definition']}" for i in results])
                res = f"[本地模式]\n【本地知识库】{content}"
            else:
                res = "[本地模式] 无匹配知识"
            memory_manager.add_message(session_id, "assistant", res)
            return res

        # ===================== 核心：AI工具调用全流程 =====================
        # 构造AI消息（动态系统提示词+最新知识清单）
        messages = [
            {"role": "system", "content": prompt_system.get_dynamic_system_prompt()},
            {"role": "user", "content": query}
        ]

        # 调用AI
        ai_response = self._call_ai_with_tool(messages, mode)
        if not ai_response:
            return "服务异常，请稍后重试"

        # 处理工具调用（AI需要查本地库）
        if "choices" in ai_response and ai_response["choices"]:
            ai_msg = ai_response["choices"][0]["message"]
            
            if "tool_calls" in ai_msg and ai_msg["tool_calls"]:
                # 支持多个工具调用
                knowledge_list = []
                for tool_call in ai_msg["tool_calls"]:
                    try:
                        arguments = json.loads(tool_call["function"]["arguments"])
                        knowledge_name = arguments["name"]
                        # 调用本地工具获取知识
                        local_knowledge = knowledge_db.get_knowledge_by_name(knowledge_name)
                        if local_knowledge:
                            knowledge_list.append(local_knowledge)
                    except Exception as e:
                        print(f"ERROR: 工具调用解析失败: {e}")
                
                if knowledge_list:
                    # 构建多知识点的详细提示词
                    knowledge_content = ""
                    for i, knowledge in enumerate(knowledge_list, 1):
                        knowledge_content += f"### 知识点{i}：{knowledge['name']}\n"
                        knowledge_content += f"{knowledge['definition']}\n\n"
                    
                    # 构建详细的AI提示词
                    detailed_prompt = f"""
你是专业的数学建模专家，基于以下本地知识库内容，详细回答用户问题。

【本地知识库】
{knowledge_content}

【用户问题】
{query}

【回答要求】
1. 详细分析用户问题中涉及的所有知识点
2. 对多个知识点进行对比分析（如果适用）
3. 提供具体的应用方法和步骤
4. 分析可能的问题和解决方案
5. 回答要专业、详细、有深度
6. 严格基于本地知识库内容回答，不要使用超出知识库的信息
"""

                    # 调用AI生成详细分析
                    detailed_messages = [
                        {"role": "system", "content": "你是专业数学建模智能助手，精准、专业、无幻觉，严格基于本地知识库内容回答"},
                        {"role": "user", "content": detailed_prompt}
                    ]

                    # 调用AI API获取详细分析
                    try:
                        url = f"{self.base_url}/chat/completions"
                        headers = {
                            "Authorization": f"Bearer {self.api_key}",
                            "Content-Type": "application/json"
                        }
                        
                        # 根据模式选择模型
                        if mode == "balanced":
                            model = settings.VOLCENGINE_MODEL_FAST
                        else:
                            model = settings.VOLCENGINE_MODEL
                            
                        payload = {
                            "model": model,
                            "messages": detailed_messages,
                            "max_tokens": 2000,
                            "temperature": 0.3
                        }
                        
                        response = self.session.post(url, headers=headers, json=payload, timeout=60)  # 增加超时时间
                        if response.status_code == 200:
                            result = response.json()
                            if "choices" in result and result["choices"]:
                                ai_analysis = result["choices"][0]["message"]["content"]
                            else:
                                # 详细的兜底回答
                                ai_analysis = "基于本地知识库的详细分析内容。"
                        else:
                            ai_analysis = "基于本地知识库的详细分析内容。"
                    except Exception as e:
                        print(f"ERROR: 生成详细分析失败: {e}")
                        ai_analysis = "基于本地知识库的详细分析内容。"

                    # 构建完整回答
                    knowledge_summary = "\n".join([f"- {k['name']}：{k['definition']}" for k in knowledge_list])
                    answer = f"""[balanced模式] 匹配本地知识，从知识库作答

【本地知识库】
{knowledge_summary}

【AI补充分析】{ai_analysis}"""
                else:
                    answer = "[balanced模式] 未找到对应本地知识"
            else:
                # AI直接回答（无需调用工具）
                content = ai_msg.get("content", "专业解答中...")
                answer = f"[balanced模式] 无匹配本地知识\n【AI补充】{content}"
        else:
            answer = "[balanced模式] AI响应异常"

        # 记忆存储
        memory_manager.add_message(session_id, "assistant", answer)
        return answer

# 全局实例
ai_engine = AIEngine()