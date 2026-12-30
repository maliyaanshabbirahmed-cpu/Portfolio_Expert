
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Muhammad Aliyaan | AI & Data Science",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */

.stApp {
    background:
        radial-gradient(ellipse at 15% 5%, rgba(91, 58, 180, 0.18), transparent 38%),
        radial-gradient(ellipse at 90% 40%, rgba(30, 100, 180, 0.12), transparent 35%),
        #080B14;
    color: #E8EAF2;
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1150px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Global typography */

h1, h2, h3 {
    font-family: 'Inter', sans-serif !important;
    color: #F4F5FA !important;
}

p {
    color: #A9B0C2;
    line-height: 1.8;
}

/* Hero section */

.hero {
    padding: 90px 30px 100px 30px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 28px;
    background: linear-gradient(
        145deg,
        rgba(23, 24, 45, 0.95),
        rgba(12, 16, 31, 0.95)
    );
    box-shadow: 0 25px 80px rgba(0,0,0,0.25);
    margin-bottom: 75px;
}

.hero-label {
    display: inline-block;
    color: #B9A2FF;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 4px;
    padding: 11px 20px;
    border: 1px solid rgba(168, 130, 255, 0.3);
    border-radius: 30px;
    background: rgba(140, 100, 255, 0.08);
    margin-bottom: 35px;
}

.hero-name {
    font-size: clamp(48px, 8vw, 100px);
    font-weight: 900;
    line-height: 0.98;
    letter-spacing: -5px;
    color: #FFFFFF;
    margin: 0;
}

.hero-name span {
    background: linear-gradient(90deg, #A78BFA, #65B8FF);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}

.hero-subtitle {
    font-size: clamp(16px, 2vw, 21px);
    font-weight: 600;
    color: #D5C8FF;
    margin-top: 32px;
    letter-spacing: 0.5px;
}

.hero-description {
    max-width: 650px;
    margin: 18px auto 0 auto;
    font-size: 16px;
    line-height: 1.9;
    color: #A9B0C2;
}

/* Section headings */

.section-label {
    color: #A78BFA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.section-title {
    font-size: clamp(30px, 5vw, 43px);
    font-weight: 800;
    letter-spacing: -1.5px;
    margin-bottom: 12px;
}

.section-description {
    color: #A9B0C2;
    font-size: 15px;
    max-width: 700px;
    line-height: 1.8;
    margin-bottom: 30px;
}

/* Content cards */

.content-card {
    background: linear-gradient(
        145deg,
        rgba(25, 29, 48, 0.95),
        rgba(15, 19, 34, 0.95)
    );
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
    padding: 28px;
    height: 100%;
    transition: border-color 0.25s ease, transform 0.25s ease;
}

.content-card:hover {
    border-color: rgba(167, 139, 250, 0.55);
    transform: translateY(-3px);
}

.content-card h3 {
    font-size: 20px;
    margin-bottom: 12px;
}

.content-card p {
    font-size: 14px;
    margin-bottom: 0;
}

/* About section */

.about-card {
    background: rgba(20, 24, 41, 0.85);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 70px;
}

.about-card p {
    font-size: 15px;
    line-height: 2;
}

/* Skills */

div[data-testid="stExpander"] {
    background: rgba(20, 24, 41, 0.85);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 14px;
    margin-bottom: 12px;
}

div[data-testid="stExpander"] summary {
    color: #E9E5FF;
    font-weight: 600;
}

/* Contact section */

.contact-card {
    text-align: center;
    background: linear-gradient(
        135deg,
        rgba(50, 35, 91, 0.65),
        rgba(17, 31, 58, 0.85)
    );
    border: 1px solid rgba(167, 139, 250, 0.25);
    border-radius: 24px;
    padding: 55px 25px;
    margin-top: 25px;
}

.contact-card h2 {
    font-size: 34px;
    font-weight: 800;
}

.contact-card p {
    max-width: 650px;
    margin: 15px auto 28px auto;
}

.social-link {
    display: inline-block;
    text-decoration: none !important;
    color: #FFFFFF !important;
    background: rgba(167, 139, 250, 0.15);
    border: 1px solid rgba(167, 139, 250, 0.5);
    padding: 13px 23px;
    border-radius: 10px;
    font-weight: 600;
    margin: 7px;
    transition: 0.2s ease;
}

.social-link:hover {
    background: #8B5CF6;
    border-color: #8B5CF6;
}

/* Footer */

.portfolio-footer {
    text-align: center;
    color: #737D91;
    font-size: 12px;
    letter-spacing: 1px;
    padding-top: 40px;
    padding-bottom: 10px;
}

/* Mobile responsiveness */

@media screen and (max-width: 768px) {

    .block-container {
        padding-left: 18px;
        padding-right: 18px;
        padding-top: 1.5rem;
    }

    .hero {
        padding: 65px 15px;
        border-radius: 20px;
        margin-bottom: 50px;
    }

    .hero-name {
        letter-spacing: -2px;
    }

    .hero-label {
        letter-spacing: 2px;
        font-size: 10px;
    }

    .about-card {
        padding: 23px;
    }

    .contact-card {
        padding: 40px 18px;
    }

    .contact-card h2 {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HERO SECTION
# --------------------------------------------------

st.markdown("""
<div class="hero">

    <div class="hero-label">
        PERSONAL PORTFOLIO · 2026
    </div>

    <h1 class="hero-name">
        MUHAMMAD<br>
        ALIYAAN<br>
        <span>SHABBIR AHMED</span>
    </h1>

    <div class="hero-subtitle">
        AI &amp; Data Science Learner · Python Developer
    </div>

    <div class="hero-description">
        Exploring artificial intelligence, developing software
        applications, and building practical solutions through technology.
    </div>

</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# ABOUT ME
# --------------------------------------------------

st.markdown("""
<div class="section-label">INTRODUCTION</div>
<div class="section-title">About Me</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="about-card">

<p>
I am an aspiring Artificial Intelligence and Data Science developer
interested in understanding how technology can be used to solve
practical problems.
</p>

<p>
My learning journey includes Python programming, data analysis,
statistics, machine learning, deep learning, computer vision,
and Generative AI.
</p>

<p>
I explore technologies such as NumPy, Pandas, Matplotlib,
Scikit-learn, TensorFlow, Keras, OpenAI and Gemini APIs,
LangChain, and Streamlit.
</p>

<p>
I am also interested in building AI-powered applications,
experimenting with agentic workflows, and learning how to
develop, evaluate, and deploy software solutions.
</p>

<p>
My current priority is to strengthen my technical foundations,
improve my problem-solving ability, and gain practical experience
through consistent development.
</p>

</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# AREAS OF FOCUS
# --------------------------------------------------

st.markdown("""
<div class="section-label">WHAT I EXPLORE</div>
<div class="section-title">Areas of Focus</div>
<div class="section-description">
The main technical fields I am currently exploring and developing.
</div>
""", unsafe_allow_html=True)

focus1, focus2, focus3 = st.columns(3)

with focus1:
    st.markdown("""
    <div class="content-card">
        <h3>Artificial Intelligence</h3>
        <p>
        Exploring intelligent systems, machine learning,
        neural networks, deep learning, and AI applications.
        </p>
    </div>
    """, unsafe_allow_html=True)

with focus2:
    st.markdown("""
    <div class="content-card">
        <h3>Data Science</h3>
        <p>
        Working with data analysis, data processing,
        visualization, statistics, and exploratory data analysis.
        </p>
    </div>
    """, unsafe_allow_html=True)

with focus3:
    st.markdown("""
    <div class="content-card">
        <h3>Generative AI</h3>
        <p>
        Learning about large language models, prompt engineering,
        APIs, and agentic AI workflows.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# SKILLS EXPLORER
# --------------------------------------------------

st.markdown("""
<div class="section-label" style="margin-top:75px;">
TECHNICAL KNOWLEDGE
</div>
<div class="section-title">Skills Explorer</div>
<div class="section-description">
Explore the technologies and concepts I am studying and practising.
</div>
""", unsafe_allow_html=True)


with st.expander("01 · Python Programming", expanded=False):
    st.write("""
    - Python fundamentals
    - Functions and modules
    - Object-oriented programming concepts
    - File handling
    - Application development
    """)

with st.expander("02 · Data Science & Analytics", expanded=False):
    st.write("""
    - NumPy
    - Pandas
    - Matplotlib
    - Seaborn
    - Exploratory Data Analysis (EDA)
    - Statistics and data visualization
    """)

with st.expander("03 · Machine Learning", expanded=False):
    st.write("""
    - Supervised learning
    - Unsupervised learning
    - Model evaluation
    - Classification and regression
    - Scikit-learn
    """)

with st.expander("04 · Deep Learning & Computer Vision", expanded=False):
    st.write("""
    - Artificial Neural Networks (ANN)
    - Convolutional Neural Networks (CNN)
    - TensorFlow and Keras
    - Object detection concepts
    - YOLO
    """)

with st.expander("05 · Generative AI & Agentic AI", expanded=False):
    st.write("""
    - Large Language Models (LLMs)
    - Prompt engineering
    - OpenAI and Gemini APIs
    - LangChain
    - Agentic workflows
    """)

with st.expander("06 · Development Tools", expanded=False):
    st.write("""
    - Streamlit
    - Git and GitHub
    - Application development
    - API integration
    - Application deployment
    """)


# --------------------------------------------------
# CONNECT WITH ME
# --------------------------------------------------

st.markdown("""
<div class="section-label" style="margin-top:75px; text-align:center;">
LET'S CONNECT
</div>

<div class="contact-card">

    <h2>Let's Connect &amp; Collaborate</h2>

    <p>
        I am interested in connecting with developers, technology
        enthusiasts, and people working in Artificial Intelligence
        and Data Science.
        <br><br>
        Feel free to visit my professional profiles and connect with me.
    </p>

    <a class="social-link"
       href="https://www.linkedin.com/in/m-aliyaan-shabbir-ahmed"
       target="_blank"
       rel="noopener noreferrer">
       LinkedIn Profile ↗
    </a>

    <a class="social-link"
       href="https://x.com/Muhamad_Aliyaan"
       target="_blank"
       rel="noopener noreferrer">
       Follow on X ↗
    </a>

</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="portfolio-footer">
    MUHAMMAD ALIYAAN SHABBIR AHMED
    <br><br>
    AI &amp; DATA SCIENCE · PYTHON DEVELOPMENT
    <br><br>
    © 2026 · PERSONAL PORTFOLIO
</div>
""", unsafe_allow_html=True)
