from .db_manager import knowledge_db
import Levenshtein
import re
from typing import List, Tuple, Dict, Set

# 搜索函数
def hybrid_search(query: str, top_k=20, filter_tag=None) -> List[Tuple[str, float, dict]]:
    """混合搜索实现"""
    # 从数据库获取所有知识点
    all_items = knowledge_db.search("")
    
    # 提取查询关键词
    query_keywords = extract_keywords(query)
    
    # 快速关键词匹配
    candidate_items = []
    if query_keywords:
        for item in all_items:
            item_name = item["name"].lower()
            item_def = item.get("definition", "").lower()
            
            # 检查关键词匹配
            matched = False
            for keyword in query_keywords:
                if keyword in item_name or keyword in item_def:
                    matched = True
                    break
            if matched:
                candidate_items.append(item)
    else:
        candidate_items = all_items
    
    # 计算匹配分数
    results = []
    query_lower = query.lower()
    
    for item in candidate_items:
        # 名称相似度
        name_similarity = Levenshtein.ratio(query_lower, item["name"].lower())
        
        # 定义相似度
        definition = item.get("definition", "")
        definition_similarity = Levenshtein.ratio(query_lower, definition[:100].lower())
        
        # 综合分数
        final_score = name_similarity * 0.7 + definition_similarity * 0.3
        
        # 关键词匹配加分
        if query_keywords:
            matched_keywords = 0
            item_name_lower = item["name"].lower()
            item_def_lower = definition.lower()
            
            for keyword in query_keywords:
                if keyword in item_name_lower:
                    matched_keywords += 1
                elif keyword in item_def_lower:
                    matched_keywords += 0.5
            
            keyword_bonus = min(matched_keywords * 0.05, 0.2)
            final_score += keyword_bonus
        
        # 构建结果
        item_dict = {
            "name": item["name"],
            "desc": definition[:200] + "..." if len(definition) > 200 else definition,
            "main_tag": item.get("main_tag", "数学建模"),
            "difficulty": "INTERMEDIATE"
        }
        
        results.append((item["name"], final_score, item_dict))
    
    # 排序和限制结果
    results.sort(key=lambda x: x[1], reverse=True)
    
    # 应用标签过滤
    if filter_tag:
        filtered_results = []
        for name, score, item in results:
            if item.get("main_tag") == filter_tag.value:
                filtered_results.append((name, score, item))
        results = filtered_results
    
    return results[:top_k]

def extract_keywords(query: str) -> List[str]:
    """从查询中提取关键词列表"""
    # 移除常见问题前缀
    prefixes = ["帮我", "解释", "请问", "什么是", "如何", "请解释", "什么", "如何使用", "可以", "使用", "思路", "建模", "模型"]
    for prefix in prefixes:
        if query.startswith(prefix):
            query = query[len(prefix):].strip()
            break
    
    # 移除标点符号，提取关键词
    query = re.sub(r'[?？！!.,，。]', '', query)
    keywords = re.findall(r'\w+', query.lower())
    
    # 过滤停用词和短词
    stop_words = {"的", "了", "在", "是", "和", "与", "或", "有", "要", "能", "可以", "如何", "什么"}
    return [kw for kw in keywords if len(kw) > 1 and kw not in stop_words]

def init_search_engine():
    """初始化搜索引擎"""
    pass

# 保持向后兼容的接口
__all__ = ['hybrid_search', 'extract_keywords']