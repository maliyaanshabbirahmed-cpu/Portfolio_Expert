
import streamlit as st

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Muhammad Aliyaan Shabbir Ahmed | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# PROFILE LINKS
# ============================================================

LINKEDIN_URL = "https://www.linkedin.com/in/m-aliyaan-shabbir-ahmed"
X_URL = "https://x.com/Muhamad_Aliyaan"

# The supplied email/account text is not a complete email address.
# Replace this placeholder with your verified email address.
EMAIL_ADDRESS = "m.aliyaan.official.com"

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --background: #080A12;
    --primary: #A78BFA;
    --secondary: #60A5FA;
    --text: #F5F5F7;
    --muted: #A1A6B7;
    --border: rgba(167, 139, 250, 0.18);
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 15% 5%,
        rgba(124, 58, 237, 0.16), transparent 35%),
        radial-gradient(ellipse at 85% 35%,
        rgba(37, 99, 235, 0.10), transparent 35%),
        var(--background);
    color: var(--text);
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* HERO */

.hero {
    min-height: 520px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 65px 20px;
}

.hero-label {
    color: var(--primary);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 30px;
}

.hero-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(45px, 7.5vw, 100px);
    font-weight: 700;
    line-height: 1.06;
    letter-spacing: -4px;
    color: white;
    margin: 0;
    overflow-wrap: anywhere;
}

.hero-name span {
    background: linear-gradient(
        100deg,
        #C4B5FD,
        #8B5CF6,
        #60A5FA
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    color: #C4C7D4;
    font-size: 19px;
    font-weight: 500;
    margin-top: 28px;
}

.hero-description {
    max-width: 680px;
    color: var(--muted);
    font-size: 15px;
    line-height: 1.9;
    margin-top: 12px;
}

/* SECTION HEADINGS */

.section-label {
    color: var(--primary);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    margin-bottom: 10px;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px;
    font-weight: 700;
    color: white;
    letter-spacing: -1.5px;
    margin-bottom: 25px;
}

/* ABOUT */

.about-card {
    background: linear-gradient(
        135deg,
        rgba(24, 26, 43, 0.96),
        rgba(16, 19, 34, 0.96)
    );
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 40px;
    box-shadow: 0 20px 70px rgba(0, 0, 0, 0.20);
}

.about-text {
    color: #C1C5D3;
    font-size: 15px;
    line-height: 2;
}

.about-text strong {
    color: #C4B5FD;
    font-weight: 700;
}

/* FOCUS CARDS */

.focus-card {
    background: rgba(20, 23, 39, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.14);
    border-radius: 17px;
    padding: 26px;
    min-height: 185px;
    transition: 0.25s ease;
}

.focus-card:hover {
    border-color: rgba(167, 139, 250, 0.55);
    transform: translateY(-4px);
}

.focus-card h3 {
    color: white;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 14px;
}

.focus-card p {
    color: #A1A6B7;
    font-size: 13px;
    line-height: 1.9;
}

/* SKILLS */

.skill-intro {
    color: var(--muted);
    font-size: 14px;
    line-height: 1.9;
    margin-bottom: 20px;
}

div[data-testid="stExpander"] {
    background: rgba(19, 22, 37, 0.88);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 14px;
    margin-bottom: 12px;
}

div[data-testid="stExpander"] summary {
    color: white;
    font-weight: 600;
}

div[data-testid="stExpander"] p,
div[data-testid="stExpander"] li {
    color: #C1C5D3;
    line-height: 1.9;
    font-size: 14px;
}

/* DIVIDER */

.custom-divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(167, 139, 250, 0.4),
        transparent
    );
    margin: 55px 0;
}

/* CONTACT */

.contact-card {
    background: linear-gradient(
        135deg,
        rgba(31, 27, 54, 0.92),
        rgba(17, 24, 39, 0.94)
    );
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 40px;
    text-align: center;
}

.contact-card h3 {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 28px;
    margin-bottom: 12px;
}

.contact-card p {
    color: var(--muted);
    font-size: 14px;
    line-height: 1.9;
}

/* SOCIAL LINKS */

.social-link {
    display: inline-block;
    text-decoration: none !important;
    color: #FFFFFF !important;
    background: rgba(167, 139, 250, 0.10);
    border: 1px solid rgba(167, 139, 250, 0.30);
    border-radius: 10px;
    padding: 13px 23px;
    margin: 8px;
    font-size: 14px;
    font-weight: 600;
    transition: all 0.25s ease;
}

.social-link:hover {
    background: rgba(124, 58, 237, 0.30);
    border-color: #A78BFA;
    transform: translateY(-3px);
}

.email-text {
    color: #A1A6B7;
    font-size: 13px;
    margin-top: 20px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #73798B;
    font-size: 12px;
    padding-top: 35px;
    line-height: 2;
}

/* MOBILE */

@media (max-width: 768px) {

    .hero {
        min-height: 390px;
        padding: 45px 5px;
    }

    .hero-name {
        font-size: clamp(38px, 9vw, 65px);
        letter-spacing: -2px;
    }

    .hero-subtitle {
        font-size: 16px;
    }

    .section-title {
        font-size: 29px;
    }

    .about-card {
        padding: 23px;
    }

    .about-text {
        font-size: 14px;
        line-height: 1.9;
    }

    .contact-card {
        padding: 25px;
    }

    .social-link {
        display: block;
        margin: 12px auto;
        max-width: 260px;
    }
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# HERO SECTION
# ============================================================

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


st.markdown('<div class="custom-divider"></div>',
            unsafe_allow_html=True)


# ============================================================
# ABOUT ME
# ============================================================

st.markdown("""
<div class="section-label">01 / INTRODUCTION</div>
<div class="section-title">About Me</div>

<div class="about-card">
<div class="about-text">

I am <strong>Muhammad Aliyaan Shabbir Ahmed</strong>, an aspiring
Artificial Intelligence and Data Science developer with a strong
interest in understanding how technology works and how it can be
used to solve meaningful problems.

<br><br>

My technical learning focuses on <strong>Python programming,
data analysis, machine learning, and artificial intelligence</strong>.
I explore the Python ecosystem, including tools for numerical
computing, data manipulation, visualization, and exploratory
data analysis. I am also developing my understanding of
statistical concepts and how they support data-driven decisions.

<br><br>

In Artificial Intelligence, I am exploring both traditional
machine learning approaches and neural network concepts.
My learning includes supervised and unsupervised learning,
model evaluation, Artificial Neural Networks, Convolutional
Neural Networks, and computer vision technologies.

<br><br>

I am also interested in the rapidly evolving field of
<strong>Generative AI</strong>. I study Large Language Models,
prompt engineering, AI APIs, and agentic workflows. I experiment
with frameworks and development tools to understand how AI
systems can process information, interact with users, and
support real-world applications.

<br><br>

Beyond theoretical learning, I focus on practical development.
I use tools such as <strong>Streamlit, Git, and GitHub</strong>
to experiment with application development, manage code,
and understand deployment workflows. Building applications
helps me identify gaps in my knowledge and improve through
testing, debugging, and iteration.

<br><br>

I believe technical growth requires more than simply learning
tools or following tutorials. It requires understanding
fundamentals, solving problems independently, evaluating
results, and continuously improving the quality of one's work.

<br><br>

My long-term objective is to strengthen my foundations in
computer science, artificial intelligence, and software
engineering, while developing the ability to design and
build reliable, useful technology.

</div>
</div>
""", unsafe_allow_html=True)


st.markdown('<div class="custom-divider"></div>',
            unsafe_allow_html=True)


# ============================================================
# AREAS OF FOCUS
# ============================================================

st.markdown("""
<div class="section-label">02 / TECHNICAL INTERESTS</div>
<div class="section-title">Areas of Focus</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="focus-card">
        <h3>Artificial Intelligence</h3>
        <p>
            Exploring machine learning, neural networks,
            computer vision, Generative AI, and intelligent systems.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="focus-card">
        <h3>Data Science</h3>
        <p>
            Learning data analysis, statistical concepts,
            exploratory data analysis, and data visualization.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="focus-card">
        <h3>Software Development</h3>
        <p>
            Developing Python applications and experimenting
            with frameworks, version control, and deployment.
        </p>
    </div>
    """, unsafe_allow_html=True)


st.markdown('<div class="custom-divider"></div>',
            unsafe_allow_html=True)


# ============================================================
# SKILLS EXPLORER
# ============================================================

st.markdown("""
<div class="section-label">03 / TECHNICAL KNOWLEDGE</div>
<div class="section-title">Skills Explorer</div>

<div class="skill-intro">
    Explore the technical areas I am studying and practicing.
    Expand each category to discover related concepts and tools.
</div>
""", unsafe_allow_html=True)


with st.expander("Artificial Intelligence", expanded=False):

    with st.expander("Machine Learning"):
        st.markdown("""
        - Supervised Learning
        - Unsupervised Learning
        - Regression
        - Classification
        - Model Evaluation
        """)

    with st.expander("Deep Learning"):
        st.markdown("""
        - Artificial Neural Networks (ANN)
        - Convolutional Neural Networks (CNN)
        - TensorFlow
        - Keras
        """)

    with st.expander("Generative AI"):
        st.markdown("""
        - Large Language Models (LLMs)
        - Prompt Engineering
        - OpenAI API
        - Gemini API
        - LangChain
        - Agentic AI Workflows
        """)

    with st.expander("Computer Vision"):
        st.markdown("""
        - Image Processing
        - Object Detection
        - YOLO
        """)


with st.expander("Data Science", expanded=False):
    st.markdown("""
    - NumPy
    - Pandas
    - Matplotlib
    - Seaborn
    - Exploratory Data Analysis (EDA)
    - Statistics
    - Data Visualization
    """)


with st.expander("Programming & Development", expanded=False):
    st.markdown("""
    - Python
    - Streamlit
    - Git
    - GitHub
    - Application Development
    - Deployment
    """)


st.markdown('<div class="custom-divider"></div>',
            unsafe_allow_html=True)


# ============================================================
# CONNECT WITH ME
# ============================================================

st.markdown("""
<div class="section-label">04 / GET IN TOUCH</div>
<div class="section-title">Connect With Me</div>

<div class="contact-card">

    <h3>Let's Connect &amp; Collaborate</h3>

    <p>
        I am interested in connecting with developers, technology
        enthusiasts, and people working in Artificial Intelligence
        and Data Science.

        <br>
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


# ============================================================
# EMAIL CONTACT
# ============================================================

st.markdown("""
<div class="email-text" style="text-align:center;">
    Email contact: m.aliyaan.official.com
</div>
""", unsafe_allow_html=True)


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    © 2026 Muhammad Aliyaan Shabbir Ahmed
    <br>
    Designed with Python &amp; Streamlit
</div>
""", unsafe_allow_html=True)
