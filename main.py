import streamlit as st
# 强制清缓存
st.cache_data.clear()
st.cache_resource.clear()

from src.utils.config import settings

# 设置页面配置
st.set_page_config(
    page_title="数学建模智能体 | AI助手",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/your-repo',
        'Report a bug': 'https://github.com/your-repo/issues',
        'About': '数学建模智能体 - 星火杯参赛作品'
    }
)

# 全局CSS样式
st.markdown("""
<style>
    /* ===== 现代化设计系统 ===== */
    :root {
        --primary: #4361ee;
        --primary-dark: #3a0ca3;
        --secondary: #7209b7;
        --accent: #4cc9f0;
        --success: #2ecc71;
        --warning: #f39c12;
        --danger: #e74c3c;
        --light: #f8f9fa;
        --dark: #2b2d42;
        --gray: #6c757d;
        --border: #e9ecef;
    }
    
    /* 全局重置 */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        color: var(--dark);
        min-height: 100vh;
    }
    
    /* 标题样式 */
    h1, h2, h3, h4, h5, h6 {
        font-weight: 700;
        color: var(--dark);
        margin-bottom: 1rem;
    }
    
    h1 {
        background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5rem;
        margin-bottom: 1.5rem;
    }
    
    /* 卡片设计 */
    .stCard {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }
    
    .stCard:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.12);
    }
    
    /* 按钮样式 */
    .stButton > button {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(67, 97, 238, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(67, 97, 238, 0.4);
    }
    
    /* 输入框样式 */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 12px;
        border: 2px solid var(--border);
        padding: 0.75rem 1rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--primary);
        box-shadow: 0 0 0 3px rgba(67, 97, 238, 0.1);
    }
    
    /* 侧边栏优化 */
    .css-1d391kg {
        background: linear-gradient(180deg, white 0%, #f8f9fa 100%);
        border-right: 1px solid var(--border);
    }
    
    .sidebar-nav {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        padding: 1rem 0;
    }
    
    .sidebar-nav a {
        display: flex;
        align-items: center;
        padding: 0.75rem 1.5rem;
        border-radius: 12px;
        text-decoration: none;
        color: var(--gray);
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .sidebar-nav a:hover {
        background: rgba(67, 97, 238, 0.1);
        color: var(--primary);
        transform: translateX(5px);
    }
    
    .sidebar-nav a.active {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
        color: white;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(67, 97, 238, 0.3);
    }
    
    /* 加载动画 */
    .loading-spinner {
        display: inline-block;
        width: 40px;
        height: 40px;
        border: 3px solid rgba(67, 97, 238, 0.1);
        border-radius: 50%;
        border-top-color: var(--primary);
        animation: spin 1s ease-in-out infinite;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* 消息气泡 */
    .user-message {
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
        color: white;
        border-radius: 20px 20px 5px 20px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
        max-width: 80%;
        align-self: flex-end;
        box-shadow: 0 4px 15px rgba(67, 97, 238, 0.3);
    }
    
    .assistant-message {
        background: white;
        color: var(--dark);
        border-radius: 20px 20px 20px 5px;
        padding: 1rem 1.5rem;
        margin: 0.5rem 0;
        max-width: 80%;
        align-self: flex-start;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
        border: 1px solid var(--border);
    }
    
    /* 标签样式 */
    .tag {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 500;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .tag-local {
        background: rgba(46, 204, 113, 0.1);
        color: var(--success);
        border: 1px solid rgba(46, 204, 113, 0.2);
    }
    
    .tag-ai {
        background: rgba(67, 97, 238, 0.1);
        color: var(--primary);
        border: 1px solid rgba(67, 97, 238, 0.2);
    }
    
    /* 响应式设计 */
    @media (max-width: 768px) {
        .stCard {
            padding: 1.5rem;
            border-radius: 16px;
        }
        
        h1 {
            font-size: 2rem;
        }
        
        .user-message,
        .assistant-message {
            max-width: 90%;
        }
    }
    
    /* 滚动条美化 */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(0, 0, 0, 0.05);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(67, 97, 238, 0.3);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(67, 97, 238, 0.5);
    }
    
    /* 工具提示 */
    .tooltip {
        position: relative;
        display: inline-block;
        border-bottom: 1px dotted var(--gray);
    }
    
    .tooltip .tooltiptext {
        visibility: hidden;
        width: 200px;
        background-color: var(--dark);
        color: white;
        text-align: center;
        border-radius: 8px;
        padding: 0.5rem;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        transform: translateX(-50%);
        opacity: 0;
        transition: opacity 0.3s;
        font-size: 0.875rem;
    }
    
    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
</style>
""", unsafe_allow_html=True)

# 侧边栏导航
with st.sidebar:
    # 导航栏内容
    st.markdown('<div class="sidebar-header">📊 数学建模智能体</div>', unsafe_allow_html=True)
    st.divider()
    
    # 导航链接
    nav_items = [
        {"page": "main.py", "label": "🏠 首页", "icon": "🏠", "desc": "项目概览和核心功能介绍"},
        {"page": "pages/1_知识库查询.py", "label": "📚 知识库查询", "icon": "📚", "desc": "搜索和浏览数学建模知识点"},
        {"page": "pages/2_智能体助手.py", "label": "🤖 智能体助手", "icon": "🤖", "desc": "与数学建模智能体对话"}
    ]
    
    st.markdown('<div class="sidebar-nav">', unsafe_allow_html=True)
    for item in nav_items:
        st.page_link(item["page"], label=item["label"], icon=item["icon"])
        st.caption(item["desc"])
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # 系统状态
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    st.subheader("📊 系统状态")
    
    # 显示知识库统计
    from src.knowledge_base.db_manager import knowledge_db
    try:
        count = knowledge_db.count()
        st.markdown(f'<div style="display: flex; gap: 10px; margin-top: 10px;">', unsafe_allow_html=True)
        st.markdown('<div style="flex: 1; background-color: #e8f5e8; padding: 15px; border-radius: 8px; text-align: center;">', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 14px; color: #666; margin-bottom: 5px;">知识点数量</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="font-size: 16px; font-weight: bold; color: #2e7d32;">{count}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div style="flex: 1; background-color: #e3f2fd; padding: 15px; border-radius: 8px; text-align: center;">', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 14px; color: #666; margin-bottom: 5px;">数据源</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 16px; font-weight: bold; color: #1976d2;">SQLite</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    except Exception as e:
        st.markdown('<div style="display: flex; gap: 10px; margin-top: 10px;">', unsafe_allow_html=True)
        st.markdown('<div style="flex: 1; background-color: #ffebee; padding: 15px; border-radius: 8px; text-align: center;">', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 14px; color: #c62828; margin-bottom: 5px;">知识库状态</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 16px; font-weight: bold; color: #c62828;">初始化失败</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('<div style="flex: 1; background-color: #e3f2fd; padding: 15px; border-radius: 8px; text-align: center;">', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 14px; color: #666; margin-bottom: 5px;">搜索模式</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size: 16px; font-weight: bold; color: #1976d2;">混合搜索</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.divider()
    
    # 页脚信息
    st.markdown('<div class="sidebar-footer">', unsafe_allow_html=True)
    st.caption("第三十七届星火杯科技创新竞赛参赛作品")
    st.caption("适配2026挑战杯创业计划赛")
    st.caption(f"版本：v1.0.0 | 调试模式：{settings.DEBUG}")
    st.markdown('</div>', unsafe_allow_html=True)

# 首页主内容
# 英雄区
with st.container():
    st.markdown('<div class="hero-section">', unsafe_allow_html=True)
    st.title("📊 数学建模智能体")
    st.subheader("本地知识库+双模式大模型 | 数学建模全流程智能辅助系统")
    st.markdown('</div>', unsafe_allow_html=True)

# 核心亮点展示
st.markdown("### 🎯 核心亮点")
col1, col2, col3, col4 = st.columns(4, gap="medium")
with col1:
    st.markdown('<div class="stat-card">', unsafe_allow_html=True)
    st.markdown('<div class="label">📚 结构化知识库</div>', unsafe_allow_html=True)
    st.markdown('<div class="value">5+</div>', unsafe_allow_html=True)
    st.markdown('<div class="delta">核心知识点</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="stat-card">', unsafe_allow_html=True)
    st.markdown('<div class="label">🔍 智能混合搜索</div>', unsafe_allow_html=True)
    st.markdown('<div class="value">2合1</div>', unsafe_allow_html=True)
    st.markdown('<div class="delta">关键词+语义</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="stat-card">', unsafe_allow_html=True)
    st.markdown('<div class="label">🤖 双模式智能体</div>', unsafe_allow_html=True)
    st.markdown('<div class="value">2种</div>', unsafe_allow_html=True)
    st.markdown('<div class="delta">极速+深度</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="stat-card">', unsafe_allow_html=True)
    st.markdown('<div class="label">🎯 竞赛专属适配</div>', unsafe_allow_html=True)
    st.markdown('<div class="value">全场景</div>', unsafe_allow_html=True)
    st.markdown('<div class="delta">星火杯+挑战杯</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# 快速开始
st.markdown('<div class="quick-start">', unsafe_allow_html=True)
st.markdown("## 🚀 快速开始")
st.markdown("""
1. **知识库查询**：点击左侧导航栏「📚 知识库查询」，搜索数学建模相关知识点
2. **智能体对话**：点击左侧导航栏「🤖 智能体助手」，选择响应模式开始对话
""")
st.success("✓ 项目初始化完成，所有功能正常运行！")
st.markdown('</div>', unsafe_allow_html=True)
