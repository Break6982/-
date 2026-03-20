import streamlit as st
from pathlib import Path
from src.knowledge_base.tag_system import MainTag
from src.knowledge_base.search_engine import hybrid_search
from src.knowledge_base.knowledge_parser import get_knowledge
from src.knowledge_base.init_data import init_data

# 设置页面配置
st.set_page_config(
    page_title="知识库查询", 
    page_icon="📚", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .main-container {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 20px;
    }
    .search-container {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .result-container {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        max-height: 600px;
        overflow-y: auto;
    }
    .detail-container {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        max-height: 600px;
        overflow-y: auto;
    }
    .import-container {
        background-color: #f0f8ff;
        border-radius: 10px;
        padding: 15px;
        margin-top: 10px;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        padding: 8px 16px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: translateY(-1px);
        box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
        border: 1px solid #ddd;
        padding: 8px;
        transition: border-color 0.3s ease;
    }
    .stTextInput>div>div>input:focus {
        border-color: #4CAF50;
        box-shadow: 0 0 0 2px rgba(76, 175, 80, 0.2);
    }
    .stSelectbox>div>div>select {
        border-radius: 5px;
        border: 1px solid #ddd;
        padding: 8px;
        transition: border-color 0.3s ease;
    }
    .stSelectbox>div>div>select:focus {
        border-color: #4CAF50;
        box-shadow: 0 0 0 2px rgba(76, 175, 80, 0.2);
    }
    .stExpander {
        border-radius: 8px;
        overflow: hidden;
    }
    .stExpander > div:first-child {
        background-color: #f8f9fa;
        border-bottom: 1px solid #e9ecef;
    }
    .stExpander > div:last-child {
        background-color: white;
    }
    .stMetric {
        border-radius: 8px;
        overflow: hidden;
    }
    .stMetric > div {
        padding: 12px;
    }
    .stMetric label {
        font-size: 14px;
        color: #6c757d;
    }
    .stMetric value {
        font-size: 18px;
        font-weight: 600;
        color: #212529;
    }
</style>
""", unsafe_allow_html=True)

# 页面标题
st.title("📚 数学建模知识库")
st.markdown("专业、全面的数学建模知识体系")
st.divider()

# 初始化数据
if "init_done" not in st.session_state:
    try:
        init_data()
        st.session_state.init_done = True
        st.success("✓ 知识库初始化完成")
    except Exception as e:
        st.warning(f"⚠️ 初始化过程中出现错误：{str(e)}")

# 搜索区域
with st.container():
    st.markdown("### 🔍 智能搜索")
    with st.container():
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            query = st.text_input(
                "搜索关键词", 
                placeholder="如：M/M/s排队模型、SVD分解、线性回归",
                help="输入模型名称、概念或算法关键词"
            )
        with col2:
            tag_map = {"全部": None, "数学模型": MainTag.MODEL, "数学概念": MainTag.CONCEPT, "算法实现": MainTag.ALGORITHM}
            filter_tag = tag_map[st.selectbox(
                "分类筛选", 
                list(tag_map.keys()),
                help="选择知识点分类"
            )]
        with col3:
            search_btn = st.button("搜索", use_container_width=True)

# 批量导入功能
with st.container():
    with st.expander("📥 批量导入知识点", expanded=False):
        with st.container():
            # 上传文件
            uploaded_file = st.file_uploader(
                "上传Markdown格式的知识点文件", 
                type="md",
                help="支持Markdown格式的知识点文件批量导入"
            )
            
            # 模板下载功能
            import pandas as pd
            import io
            
            def create_template():
                """创建Excel模板"""
                data = {
                    'name': ['线性回归模型', 'SVD分解'],
                    'definition': ['线性回归是一种统计方法...', '奇异值分解是一种矩阵分解方法...'],
                    'main_tag': ['MODEL', 'CONCEPT'],
                    'difficulty': ['BEGINNER', 'INTERMEDIATE'],
                    'sub_tags': ['linear_algebra', 'linear_algebra'],
                    'key_formulas': ['y = mx + b', 'A = UΣV^T'],
                    'conditions': ['数据线性相关', '适用于任何矩阵'],
                    'steps': ['1. 收集数据\n2. 拟合模型\n3. 评估模型', '1. 计算协方差矩阵\n2. 求解特征值\n3. 排序特征值'],
                    'code_example': ['import numpy as np\n# 线性回归实现', 'import numpy as np\n# SVD实现']
                }
                df = pd.DataFrame(data)
                output = io.BytesIO()
                with pd.ExcelWriter(output, engine='openpyxl') as writer:
                    df.to_excel(writer, index=False, sheet_name='知识点模板')
                output.seek(0)
                return output
            
            # 下载模板按钮
            template = create_template()
            st.download_button(
                label="📋 下载Excel模板",
                data=template,
                file_name="数学建模知识点模板.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            
            # 导入按钮
            if uploaded_file and st.button("开始导入", key="import_btn"):
                temp_path = Path("temp_import.md")
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getvalue())
                try:
                    from src.knowledge_base.batch_import import import_from_markdown
                    import_from_markdown(temp_path)
                    temp_path.unlink()
                    st.success("✓ 导入完成！")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ 导入失败：{str(e)}")
                    temp_path.unlink()

st.divider()

# 搜索执行
if search_btn or query:
    with st.spinner("正在搜索..."):
        res = hybrid_search(query, filter_tag=filter_tag)
    
    if not res:
        st.warning("⚠️ 未找到相关内容，请尝试调整搜索关键词")
    else:
        st.success(f"✓ 找到 {len(res)} 个相关知识点")
        
        left, right = st.columns([1, 2], gap="large")
        
        with left:
            with st.container():
                st.markdown("### 📋 搜索结果")
                selected_id = st.radio(
                    "选择查看详情", 
                    options=[r[0] for r in res], 
                    format_func=lambda x: get_knowledge(x).name if get_knowledge(x) else x,
                    key="result_radio",
                    help="点击选择要查看的知识点"
                )
        
        with right:
            if selected_id:
                item = get_knowledge(selected_id)
                with st.container():
                    if item:
                        st.markdown(f"### 📖 {item.name}")
                        
                        # 基本信息
                        with st.container():
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.markdown("**分类：**")
                                tag_style = """
                                <span style="background-color: #e8f5e8; color: #2e7d32; padding: 4px 12px; border-radius: 16px; font-size: 14px;">
                                    {}
                                </span>
                                """
                                st.markdown(tag_style.format(item.main_tag.value), unsafe_allow_html=True)
                            with col2:
                                st.markdown("**难度：**")
                                difficulty_map = {
                                    "BEGINNER": "初级",
                                    "INTERMEDIATE": "中级",
                                    "ADVANCED": "高级"
                                }
                                difficulty = difficulty_map.get(item.difficulty, item.difficulty)
                                difficulty_style = """
                                <span style="background-color: #e3f2fd; color: #1976d2; padding: 4px 12px; border-radius: 16px; font-size: 14px;">
                                    {}
                                </span>
                                """
                                st.markdown(difficulty_style.format(difficulty), unsafe_allow_html=True)
                            with col3:
                                st.markdown("**子标签：**")
                                sub_tags = [t.value for t in item.sub_tags]
                                if sub_tags:
                                    tags_html = ""
                                    for tag in sub_tags:
                                        tag_display = tag.replace('_', ' ').title()
                                        tags_html += f"""
                                        <span style="background-color: #f3e5f5; color: #7b1fa2; padding: 4px 12px; border-radius: 16px; font-size: 14px; margin-right: 8px; margin-bottom: 8px; display: inline-block;">
                                            {tag_display}
                                        </span>
                                        """
                                    st.markdown(tags_html, unsafe_allow_html=True)
                                else:
                                    st.markdown("无")
                    else:
                        st.markdown("### 📖 未找到知识点")
                        st.markdown("该知识点可能已被删除或不存在。")
                    
                    if item:
                        st.divider()
                        
                        # 定义部分
                        with st.expander("📝 定义", expanded=True):
                            st.markdown(item.definition)
                        
                        # 核心公式
                        if item.key_formulas:
                            with st.expander("🧮 核心公式", expanded=False):
                                for f in item.key_formulas:
                                    st.latex(f)
                        
                        # 适用条件
                        if item.conditions:
                            with st.expander("📋 适用条件", expanded=False):
                                for c in item.conditions:
                                    st.markdown(f"- {c}")
                        
                        # 实现步骤
                        if item.steps:
                            with st.expander("🔄 实现步骤", expanded=False):
                                for i, s in enumerate(item.steps, 1):
                                    # 检查步骤文本是否已经包含序号
                                    step_text = s.strip()
                                    if step_text.startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.')):
                                        # 如果已经包含序号，直接使用
                                        st.markdown(step_text)
                                    elif any(char.isdigit() for char in step_text[:5]) and '.' in step_text[:5]:
                                        # 如果包含类似 "1.1." 这样的序号，直接使用
                                        st.markdown(step_text)
                                    else:
                                        # 否则添加序号
                                        st.markdown(f"{i}. {step_text}")
                        
                        # 代码示例
                        if item.code_example:
                            with st.expander("💻 代码示例", expanded=False):
                                st.code(item.code_example, language="python")

# 知识库导入
st.divider()
with st.expander("📤 批量导入知识点", expanded=False):
    st.markdown("### 上传文件批量导入")
    
    # 文件上传
    uploaded_file = st.file_uploader(
        "选择知识库文件",
        type=["md", "json", "xlsx", "xls"],
        help="支持 Markdown(.md)、JSON(.json)、Excel(.xlsx/.xls) 格式"
    )
    
    if uploaded_file is not None:
        # 保存上传的文件
        import tempfile
        import os
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(uploaded_file.name)[1]) as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_path = tmp_file.name
        
        try:
            # 导入文件
            from src.knowledge_base.enhanced_import import import_knowledge_file
            
            if st.button("开始导入", type="primary"):
                with st.spinner("正在导入知识点..."):
                    result = import_knowledge_file(tmp_path)
                
                if result["success"]:
                    st.success(result["message"])
                    
                    if result["results"]:
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("总计", result["results"]["total"])
                        with col2:
                            st.metric("成功", result["results"]["success"], delta="导入成功")
                        with col3:
                            st.metric("失败", result["results"]["failed"], delta_color="inverse")
                        
                        # 显示错误详情
                        if result["results"]["errors"]:
                            with st.expander("错误详情", expanded=False):
                                for error in result["results"]["errors"][:10]:  # 最多显示10个错误
                                    st.error(error)
                                if len(result["results"]["errors"]) > 10:
                                    st.info(f"还有 {len(result["results"]["errors"]) - 10} 个错误未显示")
                else:
                    st.error(result["message"])
                    
                    # 显示详细错误信息
                    if "error_details" in result:
                        with st.expander("详细错误信息", expanded=False):
                            st.code(result["error_details"])
        
        finally:
            # 清理临时文件
            try:
                os.unlink(tmp_path)
            except:
                pass
    
    st.markdown("---")
    st.markdown("### 📖 导入格式说明")
    
    st.markdown("""
    #### Markdown文件格式要求
    
    **文件结构：**
    ```markdown
    # 知识点名称
    
    ## 定义
    知识点的详细定义和描述
    
    ## 分类
    - 主分类: MODEL/CONCEPT/ALGORITHM
    - 难度: BEGINNER/INTERMEDIATE/ADVANCED
    - 子标签: linear_algebra, optimization, etc.
    
    ## 核心公式
    - 公式1
    - 公式2
    
    ## 适用条件
    - 条件1
    - 条件2
    
    ## 实现步骤
    1. 步骤1
    2. 步骤2
    3. 步骤3
    
    ## 代码示例
    ```python
    # Python代码示例
    ```
    ```
    
    #### JSON文件格式要求
    
    **单个知识点：**
    ```json
    {
        "id": "unique_id",
        "name": "知识点名称",
        "definition": "知识点定义",
        "main_tag": "MODEL",
        "difficulty": "INTERMEDIATE",
        "sub_tags": "linear_algebra,optimization",
        "key_formulas": "公式1\\n公式2",
        "conditions": "条件1\\n条件2",
        "steps": "步骤1\\n步骤2\\n步骤3",
        "code_example": "print('Hello World')"
    }
    ```
    
    **多个知识点：**
    ```json
    [
        {知识点1},
        {知识点2},
        ...
    ]
    ```
    
    #### Excel模板格式要求
    
    **字段说明：**
    - `name`: 知识点名称（必填）
    - `definition`: 知识点定义（必填）
    - `main_tag`: 主分类（MODEL/CONCEPT/ALGORITHM，必填）
    - `difficulty`: 难度级别（BEGINNER/INTERMEDIATE/ADVANCED，必填）
    - `sub_tags`: 子标签，多个标签用逗号分隔（可选）
    - `key_formulas`: 核心公式，多个公式用换行符分隔（可选）
    - `conditions`: 适用条件，多个条件用换行符分隔（可选）
    - `steps`: 实现步骤，多个步骤用换行符分隔（可选）
    - `code_example`: Python代码示例（可选）
    
    **注意事项：**
    1. 请确保文件编码为UTF-8
    2. Markdown文件需使用标准Markdown语法
    3. Excel文件请使用.xlsx格式
    4. 导入前请检查数据完整性和格式正确性
    5. 文件大小限制：10MB
    """)

# 底部信息
st.divider()
st.caption("© 2026 数学建模智能体 | 第三十七届星火杯科技创新竞赛参赛作品")
