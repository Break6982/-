"""
优化版搜索引擎
专注于提升搜索速度，同时保持搜索质量
"""
import re
from typing import List, Tuple, Dict
from functools import lru_cache
import time

from .tag_system import MainTag
from .knowledge_parser import get_all_knowledge, chroma_store
from src.utils.config import settings

# 全局缓存和索引
_search_cache = {}
_keyword_index = None
_precomputed_scores = {}

class FastSearchEngine:
    """快速搜索引擎"""
    
    def __init__(self):
        self._init_index()
        self.stats = {
            "total_searches": 0,
            "cache_hits": 0,
            "avg_search_time": 0
        }
    
    def _init_index(self):
        """初始化搜索索引（延迟加载）"""
        global _keyword_index
        
        if _keyword_index is not None:
            return _keyword_index
        
        start_time = time.time()
        all_items = get_all_knowledge()
        
        # 构建优化索引
        _keyword_index = {
            "name_index": {},
            "name_lower_index": {},  # 小写名称索引
            "tag_index": {},
            "items_by_id": {},
            "all_items": all_items
        }
        
        for item in all_items:
            item_id = item.id
            
            # 存储项目引用
            _keyword_index["items_by_id"][item_id] = item
            
            # 名称索引（完整名称）
            _keyword_index["name_index"][item.name] = item_id
            
            # 小写名称索引（用于不区分大小写搜索）
            name_lower = item.name.lower()
            _keyword_index["name_lower_index"][name_lower] = item_id
            
            # 标签索引
            main_tag = item.main_tag.value
            if main_tag not in _keyword_index["tag_index"]:
                _keyword_index["tag_index"][main_tag] = []
            _keyword_index["tag_index"][main_tag].append(item_id)
        
        init_time = time.time() - start_time
        print(f"快速搜索索引初始化完成 - 耗时: {init_time:.3f}s, 项目数: {len(all_items)}")
        
        return _keyword_index
    
    @lru_cache(maxsize=1000)
    def _cached_extract_keywords(self, query: str) -> tuple:
        """缓存关键词提取结果"""
        # 快速关键词提取
        query_lower = query.lower()
        
        # 移除常见前缀
        prefixes = ("帮我", "解释", "请问", "什么是", "如何", "请解释", "什么", 
                   "如何使用", "可以", "使用", "思路", "建模", "模型", "告诉")
        
        for prefix in prefixes:
            if query_lower.startswith(prefix):
                query_lower = query_lower[len(prefix):].strip()
                break
        
        # 提取中文关键词
        chinese_words = re.findall(r'[\u4e00-\u9fff]{2,}', query_lower)
        
        # 提取英文关键词
        english_words = re.findall(r'\b[a-zA-Z]{3,}\b', query_lower)
        
        # 组合所有关键词
        all_keywords = chinese_words + english_words
        
        return tuple(all_keywords[:5])  # 最多5个关键词
    
    def _fast_name_match(self, query: str, item_name: str) -> float:
        """快速名称匹配评分"""
        query_lower = query.lower()
        name_lower = item_name.lower()
        
        # 1. 完全匹配（最高分）
        if query_lower == name_lower:
            return 1.0
        
        # 2. 名称包含查询
        if query_lower in name_lower:
            return 0.9
        
        # 3. 查询包含名称
        if name_lower in query_lower:
            return 0.8
        
        # 4. 前缀匹配
        if name_lower.startswith(query_lower[:3]):
            return 0.7
        
        # 5. 后缀匹配
        if name_lower.endswith(query_lower[-3:]):
            return 0.6
        
        # 6. 共享关键词
        query_words = set(self._cached_extract_keywords(query))
        name_words = set(re.findall(r'[\u4e00-\u9fff]{2,}|\b[a-zA-Z]{3,}\b', name_lower))
        
        common_words = query_words.intersection(name_words)
        if common_words:
            return 0.5 + len(common_words) * 0.1
        
        return 0.0
    
    def hybrid_search_fast(self, query: str, top_k: int = 10, filter_tag: str = None) -> List[Tuple[str, float, dict]]:
        """
        快速混合搜索
        目标：搜索时间 < 0.05秒
        """
        start_time = time.time()
        self.stats["total_searches"] += 1
        
        # 检查缓存
        cache_key = f"{query}_{filter_tag}_{top_k}"
        if cache_key in _search_cache:
            self.stats["cache_hits"] += 1
            return _search_cache[cache_key]
        
        # 获取索引
        index = self._init_index()
        all_items = index["all_items"]
        
        results = []
        query_lower = query.lower()
        
        # 第一阶段：快速名称匹配
        for item in all_items:
            # 标签过滤
            if filter_tag and item.main_tag.value != filter_tag:
                continue
            
            # 快速名称匹配评分
            name_score = self._fast_name_match(query, item.name)
            
            if name_score > 0.3:  # 阈值过滤
                # 构建简化结果
                item_dict = {
                    "name": item.name,
                    "desc": item.definition[:150] + "..." if len(item.definition) > 150 else item.definition,
                    "main_tag": item.main_tag.value,
                    "difficulty": item.difficulty
                }
                
                # 计算最终分数（分数越小越好，但这里我们使用相关度）
                relevance = name_score
                results.append((item.id, 1.0 - relevance, item_dict))  # 转换为距离分数
        
        # 第二阶段：如果名称匹配结果不足，进行关键词匹配
        if len(results) < top_k:
            keywords = self._cached_extract_keywords(query)
            
            if keywords:
                for item in all_items:
                    if filter_tag and item.main_tag.value != filter_tag:
                        continue
                    
                    # 检查是否已在结果中
                    if any(item.id == r[0] for r in results):
                        continue
                    
                    # 关键词匹配
                    item_text = f"{item.name} {item.definition[:100]}".lower()
                    keyword_matches = sum(1 for kw in keywords if kw in item_text)
                    
                    if keyword_matches > 0:
                        relevance = 0.3 + (keyword_matches / len(keywords)) * 0.3
                        
                        item_dict = {
                            "name": item.name,
                            "desc": item.definition[:100] + "..." if len(item.definition) > 100 else item.definition,
                            "main_tag": item.main_tag.value,
                            "difficulty": item.difficulty
                        }
                        
                        results.append((item.id, 1.0 - relevance, item_dict))
        
        # 排序：按距离分数升序（分数越小越好）
        results.sort(key=lambda x: x[1])
        
        # 限制结果数量
        final_results = results[:top_k]
        
        # 缓存结果
        _search_cache[cache_key] = final_results
        if len(_search_cache) > 1000:  # 限制缓存大小
            # 移除最旧的缓存
            oldest_key = next(iter(_search_cache))
            del _search_cache[oldest_key]
        
        search_time = time.time() - start_time
        
        # 更新统计
        self.stats["avg_search_time"] = (
            self.stats["avg_search_time"] * (self.stats["total_searches"] - 1) + search_time
        ) / self.stats["total_searches"]
        
        if search_time > 0.1:
            print(f"搜索警告: {query} - 耗时: {search_time:.3f}s, 结果: {len(final_results)}")
        
        return final_results
    
    def get_search_stats(self) -> Dict:
        """获取搜索统计"""
        return self.stats.copy()

# 全局快速搜索引擎实例
fast_search_engine = FastSearchEngine()

# 兼容性函数
def hybrid_search_fast(query: str, top_k: int = 10, filter_tag_str: str = None) -> List[Tuple[str, float, dict]]:
    """快速混合搜索（兼容接口）"""
    filter_tag = MainTag(filter_tag_str) if filter_tag_str else None
    return fast_search_engine.hybrid_search_fast(query, top_k, filter_tag.value if filter_tag else None)

def extract_keywords_fast(query: str) -> List[str]:
    """快速关键词提取"""
    return list(fast_search_engine._cached_extract_keywords(query))