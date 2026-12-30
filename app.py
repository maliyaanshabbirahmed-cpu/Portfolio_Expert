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

/* Import Fonts */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* Global Styling */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 15% 10%, rgba(101, 61, 180, 0.15), transparent 35%),
        radial-gradient(ellipse at 85% 35%, rgba(35, 105, 180, 0.10), transparent 35%),
        #080A12;
    color: #F5F5F7;
}

/* Hide Streamlit Header/Footer */
header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

/* Main Container */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* Navigation */
.nav-label {
    color: #A78BFA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

/* Hero Section */
.hero {
    min-height: 490px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 65px 20px 55px 20px;
}

.hero-label {
    color: #A78BFA;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin-bottom: 28px;
}

.hero-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(48px, 8vw, 104px);
    font-weight: 700;
    line-height: 0.99;
    letter-spacing: -5px;
    color: #FFFFFF;
    margin: 0;
}

.hero-name span {
    background: linear-gradient(100deg, #B69CFF 0%, #8B5CF6 45%, #60A5FA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    color: #B9BAC9;
    font-size: 19px;
    font-weight: 500;
    margin-top: 28px;
    letter-spacing: 0.3px;
}

.hero-description {
    max-width: 680px;
    color: #85899B;
    font-size: 15px;
    line-height: 1.9;
    margin-top: 12px;
}

/* Section Headings */
.section-label {
    color: #A78BFA;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 36px;
    font-weight: 700;
    color: #FFFFFF;
    letter-spacing: -1.5px;
    margin-bottom: 25px;
}

/* About Section */
.about-card {
    background: linear-gradient(
        135deg,
        rgba(24, 26, 43, 0.95),
        rgba(16, 19, 34, 0.95)
    );
    border: 1px solid rgba(167, 139, 250, 0.19);
    border-radius: 22px;
    padding: 38px;
    box-shadow: 0 20px 70px rgba(0, 0, 0, 0.18);
}

.about-text {
    color: #BFC3D2;
    font-size: 15px;
    line-height: 2;
    text-align: left;
}

.about-text strong {
    color: #C4B5FD;
    font-weight: 600;
}

/* Focus Cards */
.focus-card {
    background: rgba(20, 23, 39, 0.8);
    border: 1px solid rgba(148, 163, 184, 0.12);
    border-radius: 16px;
    padding: 25px;
    height: 100%;
    transition: all 0.25s ease;
}

.focus-card:hover {
    border-color: rgba(167, 139, 250, 0.55);
    transform: translateY(-4px);
}

.focus-card h3 {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 12px;
}

.focus-card p {
    color: #9298AA;
    font-size: 13px;
    line-height: 1.8;
}

/* Skill Explorer */
.skill-intro {
    color: #9298AA;
    font-size: 14px;
    line-height: 1.8;
    margin-bottom: 22px;
}

div[data-testid="stExpander"] {
    background: rgba(19, 22, 37, 0.8);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 13px;
    margin-bottom: 12px;
}

div[data-testid="stExpander"] summary {
    color: #F3F4F6;
    font-weight: 600;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #7C3AED, #4F46E5);
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border: none;
    box-shadow: 0 5px 25px rgba(124, 58, 237, 0.35);
    transform: translateY(-2px);
}

/* Divider */
.custom-divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(167, 139, 250, 0.35),
        transparent
    );
    margin: 45px 0;
}

/* Contact Section */
.contact-card {
    background: linear-gradient(
        135deg,
        rgba(31, 27, 54, 0.9),
        rgba(17, 24, 39, 0.9)
    );
    border: 1px solid rgba(167, 139, 250, 0.2);
    border-radius: 20px;
    padding: 35px;
    text-align: center;
}

.contact-card h3 {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 26px;
}

.contact-card p {
    color: #9CA3AF;
    font-size: 14px;
    line-height: 1.8;
}

/* Footer */
.footer {
    text-align: center;
    color: #656B7C;
    font-size: 12px;
    padding: 35px 0 10px 0;
    letter-spacing: 0.5px;
}

/* Mobile Responsive */
@media (max-width: 768px) {
    .hero {
        min-height: 390px;
        padding: 45px 5px;
    }

    .hero-name {
        font-size: clamp(42px, 11vw, 65px);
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
        AI & Data Science Learner · Python Developer
    </div>

    <div class="hero-description">
        Exploring artificial intelligence, developing software applications,
        and building practical solutions through technology.
    </div>

</div>
""", unsafe_allow_html=True)


st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)


# --------------------------------------------------
# ABOUT ME
# --------------------------------------------------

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


st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)


# --------------------------------------------------
# AREAS OF FOCUS
# --------------------------------------------------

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
            Exploring machine learning, neural networks, computer vision,
            Generative AI, and intelligent systems.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="focus-card">
        <h3>Data Science</h3>
        <p>
            Learning data analysis, statistical concepts, exploratory
            data analysis, and data visualization.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="focus-card">
        <h3>Software Development</h3>
        <p>
            Developing Python applications, experimenting with
            frameworks, version control, and deployment.
        </p>
    </div>
    """, unsafe_allow_html=True)


st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)


# --------------------------------------------------
# SKILLS EXPLORER
# --------------------------------------------------

st.markdown("""
<div class="section-label">03 / TECHNICAL KNOWLEDGE</div>
<div class="section-title">Skills Explorer</div>

<div class="skill-intro">
    Explore the technical areas I am studying and practicing.
    Expand each category to view its related concepts and tools.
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


st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)


# --------------------------------------------------
# CONTACT
# --------------------------------------------------

st.markdown("""
<div class="section-label">04 / CONNECT</div>
<div class="section-title">Contact</div>

<div class="contact-card">
    <h3>Let's Connect</h3>
    <p>
        Interested in technology, artificial intelligence,
        data science, or software development?
        Feel free to connect with me.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    © 2026 Muhammad Aliyaan Shabbir Ahmed
    <br><br>
    Designed with Python & Streamlit
</div>
""", unsafe_allow_html=True)
