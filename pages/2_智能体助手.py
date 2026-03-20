import streamlit as st
from src.agent.real_ai_engine_fixed import ai_engine
from src.agent.memory_manager import memory_manager
from src.utils.config import settings

# 设置页面配置
st.set_page_config(
    page_title="智能体助手", 
    page_icon="🤖", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    /* 全局样式 */
    .stApp {
        background-color: #121212;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* 标题样式 */
    .stTitle {
        color: #ffffff !important;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    /* 侧边栏样式 */
    .sidebar-section {
        background-color: #1e1e1e;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 15px;
        border: 1px solid #333;
    }
    
    /* 按钮样式 */
    .stButton>button {
        background-color: #4CAF50;
        color: white !important;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(76, 175, 80, 0.5);
    }
    
    /* 输入框样式 */
    .stTextInput>div>div>input {
        border-radius: 8px;
        border: 1px solid #333;
        padding: 10px;
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
        background-color: #2d2d2d;
        color: #ffffff !important;
    }
    .stTextInput>div>div>input:focus {
        border-color: #4CAF50;
        box-shadow: 0 0 0 2px rgba(76, 175, 80, 0.3);
    }
    
    /* 单选框样式 */
    .stRadio>div>div>label {
        padding: 10px 15px;
        border-radius: 8px;
        transition: all 0.3s ease;
        color: #ffffff !important;
    }
    .stRadio>div>div>label:hover {
        background-color: rgba(76, 175, 80, 0.2);
    }
    
    /* 消息样式 */
    .stChatMessage {
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 15px;
        animation: fadeIn 0.3s ease;
    }
    
    /* 用户消息 */
    .stChatMessage[data-testid="user"] {
        background-color: rgba(76, 175, 80, 0.15);
        border: 1px solid rgba(76, 175, 80, 0.3);
    }
    
    /* 助手消息 */
    .stChatMessage[data-testid="assistant"] {
        background-color: rgba(33, 150, 243, 0.15);
        border: 1px solid rgba(33, 150, 243, 0.3);
    }
    
    /* 动画 */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    /* 滚动条样式 */
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-track {
        background: #1e1e1e;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb {
        background: #4CAF50;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #45a049;
    }
</style>
""", unsafe_allow_html=True)

def init_data():
    """初始化数据"""
    try:
        # 初始化标准工作流程（确保知识库加载）
        from src.agent.standard_workflow import standard_workflow
        print(f"标准工作流程初始化：{len(standard_workflow.all_knowledge)}个知识点")
        
        # 初始化提示词系统（确保知识清单加载）
        from src.agent.prompt_system import prompt_system
        print("提示词系统初始化完成")
        
        # 初始化搜索引擎
        from src.knowledge_base.search_engine import init_search_engine
        init_search_engine()
        
        print("数据初始化完成 - 完全按照标准工作流程")
        
    except Exception as e:
        print(f"初始化异常：{e}")
        import traceback
        traceback.print_exc()

# 初始化检查
if "init_done" not in st.session_state:
    try:
        init_data()
        st.session_state.init_done = True
    except Exception as e:
        st.session_state.init_done = True

# 页面标题
st.title("🤖 数学建模智能体助手")
st.markdown("专业、智能的数学建模全流程辅助")
st.divider()

# 侧边栏设置
with st.sidebar:
    # 模式设置
    with st.container():
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.subheader("⚙️ 模式设置")
        # 模式选择
        mode = st.radio(
            "选择响应模式",
            options=[("快速响应模式", "local"), ("均衡模式", "balanced"), ("深度思考模式", "deep")],
            format_func=lambda x: x[0],
            index=1  # 默认选择均衡模式
        )[1]  # 获取选中的模式值
        
        # 显示模式信息
        if mode == "local":
            st.success("⚡ 使用快速响应模式 (本地知识库)")
            st.info("特点：响应速度快，离线可用，但回答可能不够深入")
        elif mode == "balanced":
            st.info("⚖️ 使用均衡模式 (豆包Mini)")
            st.info("特点：响应速度快，回答质量良好，成本低")
        else:
            st.info("🧠 使用深度思考模式 (豆包API)")
            st.info("特点：回答深入全面，但响应速度较慢，需要网络连接")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 配置状态
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.subheader("📊 系统状态")
        
        try:
            # 显示知识库状态
            from src.knowledge_base.knowledge_manager import knowledge_manager
            stats = knowledge_manager.get_knowledge_stats()
            
            st.metric("知识库", f"{stats['total_items']}个")
            st.metric("最后更新", stats['last_update'].split()[1])
            
            # 知识库详情
            with st.expander("知识库详情"):
                st.write(f"总知识点: {stats['total_items']}")
                st.write(f"标签数量: {stats['tag_count']}")
                st.write(f"关键词数: {stats['keyword_count']}")
                st.write(f"更新时间: {stats['last_update']}")
                
        except Exception:
            st.metric("知识库状态", "✓ 已初始化")
            st.metric("搜索模式", "混合搜索")
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # 对话管理
        st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
        st.subheader("🗑️ 对话管理")
        session_id = st.text_input("会话ID", value="default", placeholder="输入会话ID切换对话")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("清空对话", use_container_width=True):
                memory_manager.clear_messages(session_id)
                st.success("对话已清空")
                st.rerun()
        with col2:
            if st.button("导出对话", use_container_width=True):
                messages = memory_manager.get_messages(session_id)
                if messages:
                    st.download_button(
                        label="下载对话记录",
                        data="\n\n".join([f"{msg['role']}: {msg['content']}" for msg in messages]),
                        file_name=f"对话记录_{session_id}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
        st.markdown('</div>', unsafe_allow_html=True)

# 主聊天区域
st.subheader("💬 对话区域")

# 初始化对话历史
if "messages" not in st.session_state:
    st.session_state.messages = []

# 显示对话历史
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.markdown(message["content"], unsafe_allow_html=True)

# 用户输入
if prompt := st.chat_input("请输入您的数学建模问题..."):
    # 添加用户消息到会话状态
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # 显示用户消息
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt, unsafe_allow_html=True)
    
    # 显示助手消息
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("思考中..."):
            # 使用最终AI引擎
            if mode == "local":
                response = ai_engine.generate_response(prompt, mode=mode, session_id=session_id)
            else:
                response = ai_engine.generate_response(prompt, mode=mode, session_id=session_id)
        st.markdown(response, unsafe_allow_html=True)
    
    # 添加助手消息到会话状态
    st.session_state.messages.append({"role": "assistant", "content": response})

# 底部信息
st.divider()
st.caption("💡 提示：您可以在侧边栏切换响应模式，清空对话或导出对话记录。")