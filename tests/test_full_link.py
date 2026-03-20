"""
项目全链路测试脚本
运行命令：python -m pytest tests/test_full_link.py -v
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_config_load():
    """测试配置模块加载"""
    from src.utils.config import settings
    assert settings.BASE_DIR.exists()
    assert settings.DATA_DIR.exists()
    assert settings.VOLCENGINE_MODEL == "doubao-seed-2-0-pro-260215"
    print("✅ 配置模块加载正常")

def test_tag_system():
    """测试标签体系与数据结构"""
    from src.knowledge_base.tag_system import KnowledgeItem, MainTag, SubTag, ChildTag
    test_item = KnowledgeItem(
        id="TEST_001", name="测试知识点",
        main_tag=MainTag.MODEL, sub_tags=[SubTag.OPT_MODEL],
        definition="测试定义", key_formulas=[r"a=b+c"]
    )
    assert test_item.id == "TEST_001"
    assert test_item.main_tag == MainTag.MODEL
    print("✅ 标签体系与数据结构正常")

def test_knowledge_storage():
    """测试知识库双存储模块"""
    from src.knowledge_base.tag_system import KnowledgeItem, MainTag, SubTag
    from src.knowledge_base.knowledge_parser import save_knowledge, get_knowledge, get_all_knowledge
    test_item = KnowledgeItem(
        id="TEST_002", name="存储测试",
        main_tag=MainTag.CONCEPT, sub_tags=[SubTag.LIN_ALG],
        definition="存储测试定义"
    )
    save_knowledge(test_item)
    saved_item = get_knowledge("TEST_002")
    assert saved_item is not None
    assert saved_item.name == "存储测试"
    assert len(get_all_knowledge()) >= 5
    print("✅ 知识库双存储模块正常")

def test_search_engine():
    """测试混合搜索算法"""
    from src.knowledge_base.search_engine import hybrid_search
    results = hybrid_search("排队模型", top_k=3)
    assert len(results) >= 1
    assert "M/M/s" in results[0][2]["name"]
    print("✅ 混合搜索算法正常")

def test_memory_manager():
    """测试记忆管理模块"""
    from src.agent.memory_manager import memory_manager
    session_id = "test_session"
    memory_manager.add_message(session_id, "user", "测试问题")
    memory_manager.add_message(session_id, "assistant", "测试回复")
    history = memory_manager.get_history(session_id)
    assert len(history) == 2
    memory_manager.clear_history(session_id)
    assert len(memory_manager.get_history(session_id)) == 0
    print("✅ 记忆管理模块正常")

def test_tool_caller():
    """测试工具调用模块"""
    from src.agent.tool_caller import search_knowledge, get_knowledge_detail
    search_res = search_knowledge("线性规划", top_k=2)
    assert "线性规划" in search_res
    detail_res = get_knowledge_detail("MM_002")
    assert "线性规划" in detail_res
    print("✅ 工具调用模块正常")

def test_dual_engine():
    """测试双模式引擎初始化"""
    from src.agent.rag_core import dual_engine
    assert dual_engine is not None
    print("✅ 双模式引擎初始化正常")

if __name__ == "__main__":
    print("="*50)
    print("开始全链路测试")
    print("="*50)
    test_funcs = [
        test_config_load, test_tag_system, test_knowledge_storage,
        test_search_engine, test_memory_manager, test_tool_caller, test_dual_engine
    ]
    passed = 0
    total = len(test_funcs)
    for func in test_funcs:
        try:
            func()
            passed += 1
        except Exception as e:
            print(f"❌ {func.__name__} 测试失败：{e}")
    print("="*50)
    print(f"测试结果：{passed}/{total} 通过")
    if passed == total:
        print("🎉 全链路测试全部通过！")
        sys.exit(0)
    else:
        print("⚠️  存在测试失败项，请修复后重试")
        sys.exit(1)
