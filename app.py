import streamlit as st

st.set_page_config(
    page_title="Aliyaan | AI & Data Science Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# EDITABLE PORTFOLIO CONTENT
# Update these details as your knowledge and experience grow.
# -----------------------------------------------------------------------------
DISPLAY_NAME = "Aliyaan"
FULL_NAME = "Muhammad Aliyaan Shabbir Ahmed"
TAGLINE = "AI  •  Data Science  •  Python Developer"
ABOUT_TEXT = (
    "I’m Aliyaan, a student and developing builder focused on Python, Artificial "
    "Intelligence and Data Science. I learn by understanding concepts, practicing "
    "with tools, and applying what I learn to useful applications. This portfolio "
    "documents my technical learning journey, the areas I am exploring, and the "
    "skills I am steadily developing."
)

# The hierarchy is intentionally compact: Category → Subcategory → Topics.
# Edit descriptions and topics to keep the portfolio aligned with your real level.
SKILL_TREE = {
    "Python": {
        "icon": "🐍",
        "description": "Programming foundations and building with Python.",
        "groups": {
            "Programming Fundamentals": {
                "description": "Core concepts used to write and understand Python programs.",
                "topics": ["Variables and data types", "Conditional statements", "Loops", "Functions", "Lists, tuples and dictionaries", "Error handling"],
            },
            "Object-Oriented Programming": {
                "description": "Structuring code with reusable classes and objects.",
                "topics": ["Classes and objects", "Attributes and methods", "Inheritance", "Encapsulation"],
            },
            "Python for Applications": {
                "description": "Using Python as the foundation for practical applications.",
                "topics": ["Working with files", "Using packages and modules", "API integration", "Application logic"],
            },
        },
    },
    "Data Science": {
        "icon": "📊",
        "description": "Working with data, analysis, statistics and visualisation.",
        "groups": {
            "Data Analysis": {
                "description": "Preparing datasets and finding useful information in them.",
                "topics": ["NumPy", "Pandas", "Data cleaning", "Exploratory Data Analysis (EDA)"],
            },
            "Data Visualisation": {
                "description": "Communicating patterns and findings through charts.",
                "topics": ["Matplotlib", "Seaborn", "Choosing suitable charts", "Interpreting visual patterns"],
            },
            "Statistics": {
                "description": "Statistical concepts that support data analysis and modelling.",
                "topics": ["Descriptive statistics", "Measures of central tendency", "Measures of dispersion", "Probability fundamentals"],
            },
        },
    },
    "Machine Learning": {
        "icon": "🧠",
        "description": "Learning how models identify patterns and make predictions from data.",
        "groups": {
            "Core Concepts": {
                "description": "The workflow and concepts behind classical machine learning.",
                "topics": ["Supervised learning", "Unsupervised learning", "Training and testing data", "Feature preparation", "Model evaluation"],
            },
            "Algorithms": {
                "description": "Common model families used for prediction and classification.",
                "topics": ["Linear regression", "Logistic regression", "Decision trees", "Classification", "Clustering"],
            },
            "Model Workflow": {
                "description": "The process of preparing, training and evaluating a model.",
                "topics": ["Data preprocessing", "Model training", "Prediction", "Evaluation metrics"],
            },
        },
    },
    "Deep Learning": {
        "icon": "🕸️",
        "description": "Neural-network concepts and frameworks for learning from complex data.",
        "groups": {
            "Neural Networks": {
                "description": "The main building blocks of neural-network models.",
                "topics": ["Artificial Neural Networks (ANN)", "Layers and neurons", "Activation functions", "Loss and optimisation"],
            },
            "Computer Vision Networks": {
                "description": "Neural networks used to understand images and visual information.",
                "topics": ["Convolutional Neural Networks (CNN)", "Image classification", "Feature extraction"],
            },
            "Frameworks": {
                "description": "Tools used to build and train deep-learning models.",
                "topics": ["TensorFlow", "Keras", "Model training workflow"],
            },
        },
    },
    "Generative AI & LLMs": {
        "icon": "✧",
        "description": "Working with generative models, language models and AI APIs.",
        "groups": {
            "Large Language Models": {
                "description": "Understanding and using language models in applications.",
                "topics": ["LLM fundamentals", "Model inputs and outputs", "Context windows", "API-based model integration"],
            },
            "Prompt Engineering": {
                "description": "Designing instructions that guide model behaviour and output quality.",
                "topics": ["Instruction design", "Context and constraints", "Structured outputs", "Prompt testing and refinement"],
            },
            "AI Platforms & APIs": {
                "description": "Connecting applications to hosted generative-AI models.",
                "topics": ["OpenAI API", "Gemini API", "API requests and responses", "Managing API keys securely"],
            },
        },
    },
    "Computer Vision": {
        "icon": "◉",
        "description": "Exploring how AI systems interpret images and video.",
        "groups": {
            "Visual Recognition": {
                "description": "Identifying objects and useful visual information.",
                "topics": ["Image processing basics", "Object detection", "Image classification"],
            },
            "YOLO": {
                "description": "Working with YOLO-based real-time vision workflows.",
                "topics": ["YOLO model concepts", "Detection results", "Model inference", "Video detection"],
            },
            "Pose Estimation": {
                "description": "Understanding keypoints and human-pose detection concepts.",
                "topics": ["Pose keypoints", "Human pose estimation", "Visualising pose results"],
            },
        },
    },
    "Agentic AI": {
        "icon": "⚙",
        "description": "Exploring AI agents, connected tools and multi-step workflows.",
        "groups": {
            "Agent Fundamentals": {
                "description": "How agentic systems plan and carry out multi-step tasks.",
                "topics": ["Agent concepts", "Tools and actions", "Workflow orchestration", "State and context"],
            },
            "Frameworks & Libraries": {
                "description": "Frameworks used to organise LLM-powered applications and agents.",
                "topics": ["LangChain", "LangGraph", "Agent workflows"],
            },
            "Automation": {
                "description": "Connecting services and automating repeatable workflows.",
                "topics": ["n8n workflows", "API connections", "Workflow triggers", "Automation logic"],
            },
        },
    },
    "App Development": {
        "icon": "⌘",
        "description": "Turning Python logic and AI capabilities into usable applications.",
        "groups": {
            "Python Applications": {
                "description": "Building user-facing applications with Python tools.",
                "topics": ["Streamlit", "FastAPI", "Application structure", "User interfaces"],
            },
            "Development Workflow": {
                "description": "Organising source code and maintaining development work.",
                "topics": ["Git", "GitHub", "Dependency management", "Debugging"],
            },
            "Deployment Basics": {
                "description": "Making applications accessible outside the local computer.",
                "topics": ["Streamlit Community Cloud", "Environment variables and secrets", "Deployment configuration"],
            },
        },
    },
}

# -----------------------------------------------------------------------------
# VISUAL DESIGN
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #060713;
        --panel: rgba(13, 17, 43, 0.82);
        --panel-strong: rgba(17, 19, 52, 0.96);
        --line: rgba(137, 91, 255, 0.34);
        --purple: #a855f7;
        --cyan: #27c9ff;
        --muted: #aab2d0;
        --white: #f5f4ff;
    }
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp {
        background:
          radial-gradient(ellipse at 82% 8%, rgba(37, 104, 255, .16), transparent 32%),
          radial-gradient(ellipse at 12% 32%, rgba(153, 44, 255, .15), transparent 36%),
          linear-gradient(135deg, #050611 0%, #090b1d 48%, #050817 100%);
        color: var(--white);
    }
    [data-testid="stHeader"] { background: rgba(0,0,0,0); }
    [data-testid="stToolbar"], #MainMenu, footer { visibility: hidden; }
    .block-container { padding-top: 1.2rem; padding-bottom: 2rem; max-width: 1450px; }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(12, 13, 38, .98), rgba(5, 8, 24, .98));
        border-right: 1px solid rgba(119, 83, 232, .27);
    }
    [data-testid="stSidebar"] > div { padding-top: 1.5rem; }
    .brand {
        color: #f8f7ff; font-size: 1.35rem; font-weight: 800;
        letter-spacing: .02em; padding: .35rem 0 1.15rem 0;
    }
    .brand-mark { color: #b65cff; text-shadow: 0 0 18px #9c36ff; }
    .side-note {
        margin-top: 2rem; padding: 1rem; border: 1px solid rgba(152, 85, 255, .42);
        border-radius: 16px; color: #d7d4f4; line-height: 1.6;
        background: linear-gradient(135deg, rgba(91, 37, 161, .2), rgba(17, 31, 75, .25));
    }
    .topline {
        display:flex; align-items:center; justify-content:space-between; gap:1rem;
        border:1px solid rgba(133, 100, 255, .28); border-radius:18px;
        padding:.7rem 1.1rem; margin-bottom:1rem;
        background:rgba(9, 12, 34, .72); backdrop-filter:blur(14px);
    }
    .top-brand { font-size:1rem; font-weight:800; letter-spacing:.04em; }
    .top-brand span { color:#bc75ff; }
    .top-caption { color:#aeb6d5; font-size:.78rem; letter-spacing:.14em; text-transform:uppercase; }
    .hero {
        position:relative; overflow:hidden; padding:2.2rem 2.4rem;
        border:1px solid rgba(151, 89, 255, .57); border-radius:24px;
        background:
          radial-gradient(circle at 86% 42%, rgba(18, 164, 255, .18), transparent 26%),
          radial-gradient(circle at 88% 10%, rgba(175, 55, 255, .19), transparent 35%),
          linear-gradient(110deg, rgba(18, 14, 51, .97), rgba(5, 14, 37, .92));
        box-shadow:0 0 38px rgba(105, 43, 255, .12), inset 0 0 34px rgba(80, 80, 255, .04);
        min-height:250px;
    }
    .hero:after {
        content:'</>'; position:absolute; right:7%; top:15%;
        font-size:clamp(5rem, 12vw, 9rem); font-weight:800; letter-spacing:-.12em;
        color:rgba(50, 195, 255, .12); text-shadow:0 0 34px rgba(137, 75, 255, .5);
        transform:rotate(-7deg); pointer-events:none;
    }
    .eyebrow {
        display:inline-block; padding:.42rem .78rem; border-radius:999px;
        border:1px solid rgba(163, 100, 255, .45); background:rgba(84, 43, 151, .2);
        color:#d7c1ff; font-size:.78rem; margin-bottom:1rem;
    }
    .hero h1 { color:#fff; font-size:clamp(2.8rem, 6vw, 4.7rem); line-height:1; margin:.1rem 0 .7rem 0; font-weight:800; letter-spacing:-.055em; }
    .hero-role { font-size:clamp(1.05rem, 2.2vw, 1.5rem); font-weight:700; color:#c58aff; margin-bottom:.7rem; }
    .hero-desc { max-width:700px; color:#c9cce2; font-size:1rem; line-height:1.7; }
    .section-head { display:flex; align-items:center; justify-content:space-between; gap:1rem; margin:1.45rem 0 .85rem 0; }
    .section-title { color:#f4f1ff; font-size:1.35rem; font-weight:800; }
    .section-subtitle { color:#9da7c8; font-size:.85rem; margin-top:.18rem; }
    .panel {
        border:1px solid rgba(135, 103, 255, .34); border-radius:20px;
        background:linear-gradient(145deg, rgba(20, 22, 57, .88), rgba(8, 13, 36, .9));
        padding:1.1rem 1.2rem; box-shadow:inset 0 0 26px rgba(65, 88, 202, .035);
    }
    .about-panel { height:100%; }
    .about-panel p { color:#c7cbe0; line-height:1.72; font-size:.93rem; }
    .small-label { color:#a7b1d1; text-transform:uppercase; letter-spacing:.12em; font-size:.69rem; font-weight:700; }
    .skill-card {
        border:1px solid rgba(118, 104, 229, .43); border-radius:17px;
        min-height:145px; padding:1rem .85rem .85rem .85rem;
        background:linear-gradient(155deg, rgba(24, 29, 75, .94), rgba(8, 13, 37, .97));
        text-align:center; margin-bottom:.15rem;
    }
    .skill-icon { font-size:1.7rem; margin-bottom:.38rem; }
    .skill-name { color:#f5f2ff; font-weight:700; font-size:.96rem; margin-bottom:.34rem; }
    .skill-desc { color:#aeb8d6; font-size:.76rem; line-height:1.45; min-height:2.3rem; }
    .node-card {
        border:1px solid rgba(132, 101, 255, .4); border-radius:16px;
        padding:1rem 1.05rem; background:rgba(18, 22, 57, .78); margin:.25rem 0;
    }
    .node-title { color:#f5f2ff; font-weight:700; font-size:1rem; }
    .node-desc { color:#aeb7d3; font-size:.82rem; line-height:1.55; margin-top:.3rem; }
    .topic {
        display:inline-block; padding:.48rem .72rem; margin:.25rem .25rem .25rem 0;
        border-radius:999px; border:1px solid rgba(56, 173, 255, .25);
        background:rgba(25, 86, 141, .16); color:#dceaff; font-size:.8rem;
    }
    .footer-line { border-top:1px solid rgba(126, 103, 220, .23); margin-top:2rem; padding-top:1rem; color:#818bab; font-size:.76rem; text-align:center; }
    div.stButton > button {
        border:1px solid rgba(142, 100, 255, .52); border-radius:13px;
        color:#eeeaff; background:linear-gradient(120deg, rgba(86, 44, 160, .34), rgba(21, 73, 132, .28));
        min-height:2.55rem; font-weight:650; transition:all .18s ease;
    }
    div.stButton > button:hover {
        border-color:#32caff; color:#fff; box-shadow:0 0 18px rgba(94, 82, 255, .28);
        background:linear-gradient(120deg, rgba(117, 51, 206, .55), rgba(18, 117, 178, .4));
    }
    div[data-testid="stRadio"] > div { gap:.35rem; }
    div[data-testid="stRadio"] label {
        border:1px solid rgba(122, 100, 208, .28); border-radius:11px;
        padding:.35rem .7rem; background:rgba(17, 20, 48, .58);
    }
    .stAlert { background:rgba(18, 25, 57, .85); }
    @media (max-width: 760px) {
        .block-container { padding-left:1rem; padding-right:1rem; }
        .hero { padding:1.5rem 1.2rem; }
        .hero:after { right:3%; top:53%; font-size:4.5rem; }
        .topline { flex-direction:column; align-items:flex-start; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# SESSION STATE
# -----------------------------------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "Home"
if "selected_category" not in st.session_state:
    st.session_state.selected_category = None
if "selected_group" not in st.session_state:
    st.session_state.selected_group = None


def open_category(category: str) -> None:
    st.session_state.selected_category = category
    st.session_state.selected_group = None
    st.session_state.page = "Skills"


def open_group(group: str) -> None:
    st.session_state.selected_group = group


def go_home() -> None:
    st.session_state.page = "Home"
    st.session_state.selected_category = None
    st.session_state.selected_group = None


# Sidebar navigation
with st.sidebar:
    st.markdown(f'<div class="brand"><span class="brand-mark">✦</span> {DISPLAY_NAME}</div>', unsafe_allow_html=True)
    st.caption("PORTFOLIO NAVIGATION")
    nav_items = ["Home", "Skills", "About", "Learning Journey", "Contact"]
    for item in nav_items:
        if st.button(item, key=f"nav_{item}", use_container_width=True):
            st.session_state.page = item
            if item != "Skills":
                st.session_state.selected_category = None
                st.session_state.selected_group = None
            st.rerun()
    st.markdown(
        '<div class="side-note"><b>Dream Big.</b><br>Learn More.<br>Build Better.<br><span style="color:#b86cff">━━━━━━</span></div>',
        unsafe_allow_html=True,
    )

# Top bar
st.markdown(
    f'<div class="topline"><div class="top-brand"><span>✦</span> {DISPLAY_NAME}</div>'
    '<div class="top-caption">Personal Portfolio &nbsp; / &nbsp; Technical Learning</div></div>',
    unsafe_allow_html=True,
)

# HOME
if st.session_state.page == "Home":
    st.markdown(
        f'<div class="hero"><div class="eyebrow">✦ &nbsp; WELCOME TO MY PORTFOLIO</div>'
        f'<h1>{DISPLAY_NAME}</h1><div class="hero-role">{TAGLINE}</div>'
        '<div class="hero-desc">A focused look at what I am learning, the technologies I explore, '
        'and the technical areas I am developing.</div></div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-head"><div><div class="section-title">Skills Explorer</div>'
        '<div class="section-subtitle">Select a category to open its subcategories and topics.</div></div>'
        '<div class="small-label">Category → Subcategory → Topics</div></div>',
        unsafe_allow_html=True,
    )

    # Display all top-level categories as compact, clickable boxes.
    categories = list(SKILL_TREE.items())
    for start in range(0, len(categories), 4):
        row = categories[start:start + 4]
        cols = st.columns(len(row), gap="medium")
        for col, (category, data) in zip(cols, row):
            with col:
                st.markdown(
                    f'<div class="skill-card"><div class="skill-icon">{data["icon"]}</div>'
                    f'<div class="skill-name">{category}</div>'
                    f'<div class="skill-desc">{data["description"]}</div></div>',
                    unsafe_allow_html=True,
                )
                if st.button("Explore  →", key=f"home_{category}", use_container_width=True):
                    open_category(category)
                    st.rerun()

    st.markdown('<div style="height:.55rem"></div>', unsafe_allow_html=True)
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        st.markdown(
            f'<div class="panel about-panel"><div class="section-title">About Me</div>'
            f'<p>{ABOUT_TEXT}</p><div class="small-label">CURRENT FOCUS</div>'
            '<p style="margin-bottom:0">Python · AI · Data Science · Application Development</p></div>',
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            '<div class="panel about-panel"><div class="section-title">Learning Philosophy</div>'
            '<p>Understand the concept. Practice it. Apply it. Review what can be improved.</p>'
            '<div class="small-label">PORTFOLIO PURPOSE</div>'
            '<p style="margin-bottom:0">A transparent record of my learning and technical development — without inflated ratings or unverified statistics.</p></div>',
            unsafe_allow_html=True,
        )

# SKILLS: nested interactive navigation
elif st.session_state.page == "Skills":
    st.markdown('<div class="section-title">Skills Explorer</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">Explore the structure one level at a time.</div>', unsafe_allow_html=True)

    selected_category = st.session_state.selected_category
    selected_group = st.session_state.selected_group

    if not selected_category or selected_category not in SKILL_TREE:
        st.info("Choose a category to begin exploring.")
        categories = list(SKILL_TREE.items())
        for start in range(0, len(categories), 3):
            row = categories[start:start + 3]
            cols = st.columns(len(row), gap="medium")
            for col, (category, data) in zip(cols, row):
                with col:
                    st.markdown(
                        f'<div class="skill-card"><div class="skill-icon">{data["icon"]}</div>'
                        f'<div class="skill-name">{category}</div><div class="skill-desc">{data["description"]}</div></div>',
                        unsafe_allow_html=True,
                    )
                    if st.button("Open category  →", key=f"skills_{category}", use_container_width=True):
                        open_category(category)
                        st.rerun()
    else:
        data = SKILL_TREE[selected_category]
        st.markdown(
            f'<div class="node-card"><div class="small-label">SELECTED CATEGORY</div>'
            f'<div class="node-title">{data["icon"]} &nbsp; {selected_category}</div>'
            f'<div class="node-desc">{data["description"]}</div></div>',
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns([1, 5])
        with c1:
            if st.button("← All categories", use_container_width=True):
                st.session_state.selected_category = None
                st.session_state.selected_group = None
                st.rerun()
        with c2:
            if selected_group and st.button("← Subcategories", use_container_width=False):
                st.session_state.selected_group = None
                st.rerun()

        groups = data["groups"]
        if not selected_group:
            st.markdown('<div class="section-head"><div><div class="section-title">Choose a subcategory</div>'
                        '<div class="section-subtitle">Click one box to reveal the topics inside it.</div></div></div>', unsafe_allow_html=True)
            group_items = list(groups.items())
            cols = st.columns(min(3, len(group_items)), gap="medium")
            for idx, (group, group_data) in enumerate(group_items):
                with cols[idx % len(cols)]:
                    st.markdown(
                        f'<div class="node-card"><div class="node-title">{group}</div>'
                        f'<div class="node-desc">{group_data["description"]}</div></div>',
                        unsafe_allow_html=True,
                    )
                    if st.button("Explore topics  →", key=f"group_{selected_category}_{group}", use_container_width=True):
                        open_group(group)
                        st.rerun()
        else:
            group_data = groups[selected_group]
            st.markdown(
                f'<div class="node-card"><div class="small-label">SELECTED SUBCATEGORY</div>'
                f'<div class="node-title">{selected_group}</div>'
                f'<div class="node-desc">{group_data["description"]}</div></div>',
                unsafe_allow_html=True,
            )
            st.markdown('<div class="section-head"><div><div class="section-title">Topics</div>'
                        '<div class="section-subtitle">The concepts and tools included in this area.</div></div></div>', unsafe_allow_html=True)
            topic_cols = st.columns(2, gap="medium")
            for idx, topic in enumerate(group_data["topics"]):
                with topic_cols[idx % 2]:
                    st.markdown(f'<div class="node-card"><div class="node-title">{topic}</div>'
                                '<div class="node-desc">Part of my ongoing technical learning and practice.</div></div>',
                                unsafe_allow_html=True)

# ABOUT
elif st.session_state.page == "About":
    st.markdown('<div class="section-title">About Me</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="panel"><div class="small-label">INTRODUCTION</div>'
        f'<div class="node-title" style="font-size:1.5rem;margin-top:.55rem">{FULL_NAME}</div>'
        f'<p style="color:#c7cbe0;line-height:1.8;margin-top:.9rem">{ABOUT_TEXT}</p>'
        f'<div class="small-label" style="margin-top:1.1rem">AREAS OF INTEREST</div>'
        '<div style="margin-top:.55rem"><span class="topic">Python</span><span class="topic">Artificial Intelligence</span>'
        '<span class="topic">Data Science</span><span class="topic">Generative AI</span>'
        '<span class="topic">Computer Vision</span><span class="topic">Agentic AI</span></div></div>',
        unsafe_allow_html=True,
    )

# LEARNING JOURNEY
elif st.session_state.page == "Learning Journey":
    st.markdown('<div class="section-title">Learning Journey</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-subtitle">A developing path of study, practice and application.</div>', unsafe_allow_html=True)
    journey = [
        ("Programming Foundations", "Building a foundation in Python and problem-solving."),
        ("Data & Machine Learning", "Studying data analysis, statistics and classical machine-learning concepts."),
        ("AI & Deep Learning", "Exploring neural networks, computer vision and generative AI."),
        ("Agents & Applications", "Learning to connect models, tools and workflows into useful applications."),
    ]
    for idx, (title, desc) in enumerate(journey, start=1):
        st.markdown(
            f'<div class="node-card"><div class="small-label">STAGE {idx}</div>'
            f'<div class="node-title">{title}</div><div class="node-desc">{desc}</div></div>',
            unsafe_allow_html=True,
        )

# CONTACT
elif st.session_state.page == "Contact":
    st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="panel"><div class="node-title">Professional communication</div>'
        '<p style="color:#c7cbe0;line-height:1.7">For questions, learning discussions or future collaboration, '
        'add your preferred public email or professional profile link to the contact settings in <code>app.py</code> '
        'before publishing this portfolio.</p></div>',
        unsafe_allow_html=True,
    )

st.markdown('<div class="footer-line">Aliyaan · Personal Technical Portfolio · Learning, Practicing, Building</div>', unsafe_allow_html=True)
