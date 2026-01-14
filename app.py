import streamlit as st

# Page config
st.set_page_config(
    page_title="Sanjana Ramgarhia - AI/ML Engineer Portfolio",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .hero-icon {
        font-size: 3rem;
        margin-bottom: 0.5rem;
        animation: float 3s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-10px) rotate(5deg); }
    }
    
    .hero-title {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #ff6b9d, #c44569, #ff6b9d);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        animation: gradientShift 3s ease-in-out infinite;
    }
    
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .dynamic-skill {
        color: #ff6b9d;
        font-weight: 600;
        position: relative;
        display: inline-block;
        animation: skillGlow 2s ease-in-out infinite;
    }
    
    .dynamic-skill::after {
        content: '';
        position: absolute;
        right: -8px;
        top: 0;
        width: 3px;
        height: 100%;
        background: linear-gradient(135deg, #ff6b9d, #c44569);
        animation: cursorBlink 1s infinite;
    }
    
    @keyframes skillGlow {
        0%, 100% { text-shadow: 0 0 5px rgba(255, 107, 157, 0.3); }
        50% { text-shadow: 0 0 20px rgba(255, 107, 157, 0.6), 0 0 30px rgba(255, 107, 157, 0.4); }
    }
    
    @keyframes cursorBlink {
        0%, 50% { opacity: 1; }
        51%, 100% { opacity: 0; }
    }
    
    .hero-container {
        animation: fadeInUp 1s ease-out;
    }
    
    @keyframes fadeInUp {
        from { 
            opacity: 0; 
            transform: translateY(30px); 
        }
        to { 
            opacity: 1; 
            transform: translateY(0); 
        }
    }
    
    .hero-subtitle {
        font-size: 1.1rem;
        color: #b8b8b8;
        max-width: 600px;
        margin: 0 auto 1rem;
        line-height: 1.6;
    }
    
    .section-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, #ff6b9d, #c44569);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .project-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 2rem;
        margin-bottom: 2rem;
        transition: transform 0.3s ease;
    }
    
    .project-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(255, 107, 157, 0.2);
    }
    
    .skill-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 2rem;
        margin-bottom: 1rem;
    }
    
    .contact-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 2rem;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #ff6b9d, #c44569) !important;
        color: white !important;
        border: none !important;
        border-radius: 25px !important;
        padding: 12px 30px !important;
        font-weight: 600 !important;
    }
    
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 8px !important;
        color: #ffffff !important;
    }
    
    .profile-photo {
        width: 200px;
        height: 200px;
        border-radius: 50%;
        border: 4px solid rgba(255, 107, 157, 0.6);
        box-shadow: 0 0 30px rgba(255, 107, 157, 0.4);
        object-fit: cover;
        margin: 0 auto 1rem;
        display: block;
        animation: photoGlow 3s ease-in-out infinite;
    }
    
    @keyframes photoGlow {
        0%, 100% { 
            box-shadow: 0 0 30px rgba(255, 107, 157, 0.4);
            border-color: rgba(255, 107, 157, 0.6);
        }
        50% { 
            box-shadow: 0 0 50px rgba(255, 107, 157, 0.8);
            border-color: rgba(255, 107, 157, 1);
        }
    }
    
    @keyframes photoFloat {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        33% { transform: translateY(-8px) rotate(1deg); }
        66% { transform: translateY(4px) rotate(-1deg); }
    }
    
    @keyframes photoOrbit {
        0% { transform: rotate(0deg) translateX(15px) rotate(0deg); }
        100% { transform: rotate(360deg) translateX(15px) rotate(-360deg); }
    }
    
    .photo-container {
        position: relative;
        display: inline-block;
        animation: photoFloat 6s ease-in-out infinite;
    }
    
    .photo-container::before {
        content: '';
        position: absolute;
        top: -20px;
        left: -20px;
        right: -20px;
        bottom: -20px;
        border: 2px solid transparent;
        border-radius: 50%;
        background: linear-gradient(45deg, rgba(255, 107, 157, 0.3), rgba(196, 69, 105, 0.3), rgba(255, 107, 157, 0.3));
        animation: photoOrbit 8s linear infinite;
        z-index: -1;
    }
    
    .photo-container::after {
        content: '✨';
        position: absolute;
        top: 10px;
        right: 10px;
        font-size: 1.5rem;
        animation: sparkle 2s ease-in-out infinite;
        z-index: 2;
    }
    
    @keyframes sparkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8) rotate(0deg); }
        50% { opacity: 1; transform: scale(1.2) rotate(180deg); }
    }
    
    .professional-section {
        background: rgba(255, 255, 255, 0.02);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .professional-section:hover {
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(255, 107, 157, 0.2);
        transform: translateY(-2px);
        box-shadow: 0 10px 30px rgba(255, 107, 157, 0.1);
    }
    
    /* Custom tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 20px;
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 25px;
        padding: 15px 25px;
        margin: 2rem 0 3rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        justify-content: center;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 55px;
        min-width: 140px;
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 18px;
        color: #ffffff;
        font-weight: 600;
        font-size: 0.95rem;
        border: 1px solid rgba(255, 255, 255, 0.12);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        margin: 0 5px;
        position: relative;
        overflow: hidden;
        text-transform: none;
        letter-spacing: 0.5px;
    }
    
    .stTabs [data-baseweb="tab"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
        transition: left 0.6s;
    }
    
    .stTabs [data-baseweb="tab"]:hover::before {
        left: 100%;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ff6b9d, #c44569, #ff6b9d) !important;
        background-size: 200% 200% !important;
        animation: gradientShift 3s ease-in-out infinite !important;
        color: #ffffff !important;
        border-color: rgba(255, 107, 157, 0.6) !important;
        box-shadow: 0 8px 25px rgba(255, 107, 157, 0.4), 0 0 20px rgba(255, 107, 157, 0.2) !important;
        transform: translateY(-3px) !important;
        font-weight: 700 !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 107, 157, 0.15);
        border-color: rgba(255, 107, 157, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 107, 157, 0.2);
        color: #ff6b9d;
    }
    
    .stTabs [aria-selected="true"]:hover {
        transform: translateY(-4px) !important;
        box-shadow: 0 10px 30px rgba(255, 107, 157, 0.5), 0 0 25px rgba(255, 107, 157, 0.3) !important;
    }
    
    /* Tab content styling */
    .stTabs [data-baseweb="tab-panel"] {
        padding-top: 2rem;
    }
    
    /* Fix text visibility issues */
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #ffffff !important;
    }
    
    .stProgress > div > div > div {
        background-color: rgba(255, 107, 157, 0.8) !important;
    }
    
    .stProgress > div > div {
        background-color: rgba(255, 255, 255, 0.1) !important;
    }
    
    /* Make all text in columns clearly visible */
    div[data-testid="column"] p {
        color: #ffffff !important;
        font-weight: 500 !important;
    }
    
    div[data-testid="column"] strong {
        color: #ff6b9d !important;
        font-weight: 700 !important;
    }
    
    /* Skills section text visibility */
    .stWrite p {
        color: #ffffff !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
    }
    
    .stWrite strong {
        color: #ff6b9d !important;
        font-weight: 700 !important;
    }
    
    /* Project tech stack visibility */
    .stColumns p {
        color: #ffffff !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    .stColumns strong {
        color: #ff6b9d !important;
        font-weight: 700 !important;
    }
    
    /* Enhanced link button styling */
    .stLinkButton > a {
        background: linear-gradient(135deg, rgba(255, 107, 157, 0.1), rgba(196, 69, 105, 0.1)) !important;
        border: 1px solid rgba(255, 107, 157, 0.3) !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        padding: 12px 20px !important;
        transition: all 0.3s ease !important;
        text-decoration: none !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .stLinkButton > a:hover {
        background: linear-gradient(135deg, rgba(255, 107, 157, 0.2), rgba(196, 69, 105, 0.2)) !important;
        border-color: rgba(255, 107, 157, 0.6) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(255, 107, 157, 0.3) !important;
        color: #ff6b9d !important;
    }
    
    .stLinkButton > a:active {
        transform: translateY(0px) !important;
    }
    
    /* Fix form label visibility */
    .stTextInput > label, .stTextArea > label {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: #b8b8b8 !important;
    }
    
    /* Form styling improvements */
    .stForm {
        background: rgba(255, 255, 255, 0.02) !important;
        border-radius: 15px !important;
        padding: 1.5rem !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Hero Section with name on left and photo on right
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div style="padding-top: 2rem;">
            <h1 class="hero-title" style="margin-bottom: 1rem; text-align: left;">Sanjana Ramgarhia</h1>
            <div style="font-size: 1.4rem; color: #ffffff; margin-bottom: 1rem;">
                <span class="dynamic-skill">Python AI/ML Developer</span>
            </div>
            <p style="font-size: 1.1rem; color: #b8b8b8; line-height: 1.6; max-width: 500px;">
                Python developer skilled in building intelligent applications with machine learning, Python Frameworks and AI-assisted tools. Looking to contribute to AI/ML-driven projects and grow in real-world development environments.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Profile Photo on the right with professional animations
        try:
            st.markdown("""
            <div class="photo-container" style="text-align: center; margin: 2rem auto;">
            """, unsafe_allow_html=True)
            
            st.image("myphoto-modified.png", width=250)
            
            st.markdown("""
            </div>
            """, unsafe_allow_html=True)
            
            # Apply enhanced circular styling with animations
            st.markdown("""
            <style>
            div[data-testid="column"]:nth-child(2) .stImage > img {
                border-radius: 50% !important;
                border: 4px solid rgba(255, 107, 157, 0.6) !important;
                box-shadow: 0 0 30px rgba(255, 107, 157, 0.4) !important;
                object-fit: cover !important;
                width: 250px !important;
                height: 250px !important;
                animation: photoGlow 3s ease-in-out infinite !important;
                transition: all 0.3s ease !important;
            }
            
            div[data-testid="column"]:nth-child(2) .stImage > img:hover {
                transform: scale(1.05) !important;
                box-shadow: 0 0 50px rgba(255, 107, 157, 0.8) !important;
            }
            </style>
            """, unsafe_allow_html=True)
        except:
            # Enhanced fallback with animations
            st.markdown("""
            <div class="photo-container" style="text-align: center; margin: 2rem auto;">
                <div style="width: 250px; height: 250px; border-radius: 50%; border: 4px solid rgba(255, 107, 157, 0.6); 
                            background: linear-gradient(135deg, rgba(255, 107, 157, 0.2), rgba(196, 69, 105, 0.2)); 
                            display: flex; align-items: center; justify-content: center; 
                            box-shadow: 0 0 30px rgba(255, 107, 157, 0.4);
                            animation: photoGlow 3s ease-in-out infinite;">
                    <span style="font-size: 5rem;">👤</span>
                </div>
                <p style="color: #ff6b9d; font-size: 0.9rem; margin-top: 1rem;">Add 'myphoto-modified.png'</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Create tabs using Streamlit's native tab functionality
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🏠 Home", "👤 About", "🛠️ Skills", "📦 Projects", "📧 Contact"])
    
    with tab1:
        show_home()
    
    with tab2:
        show_about()
    
    with tab3:
        show_skills()
    
    with tab4:
        show_projects()
    
    with tab5:
        show_contact()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; color: #b8b8b8;">
        <p>© 2025 Sanjana Ramgarhia. Built with ❤️ using Streamlit</p>
        <p>AI/ML Engineer Portfolio</p>
    </div>
    """, unsafe_allow_html=True)

def show_home():
    # About Section
    st.markdown('<h2 class="section-title">About Me</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="skill-card">
        <p style="color: #b8b8b8; font-size: 1.1rem; line-height: 1.8; text-align: center;">
            I started with a curiosity for how data can teach machines to solve problems. Along the way, I learned Python, built ML models, explored Generative AI, and created applications that reflect my growth. Today, I focus on turning ideas into interactive AI-driven projects that make an impact. 
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: rgba(255, 255, 255, 0.05); border-radius: 15px; border: 1px solid rgba(255, 255, 255, 0.1);">
            <h3 style="color: #ff6b9d; font-size: 1.5rem; margin-bottom: 0.5rem;">2022-2025</h3>
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem;">Education Period</p>
            <p style="color: #b8b8b8; font-size: 0.9rem;">Current</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: rgba(255, 255, 255, 0.05); border-radius: 15px; border: 1px solid rgba(255, 255, 255, 0.1);">
            <h3 style="color: #ff6b9d; font-size: 1.5rem; margin-bottom: 0.5rem;">BCA</h3>
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem;">Education</p>
            <p style="color: #b8b8b8; font-size: 0.9rem;">Computer Application</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: rgba(255, 255, 255, 0.05); border-radius: 15px; border: 1px solid rgba(255, 255, 255, 0.1);">
            <h3 style="color: #ff6b9d; font-size: 1.5rem; margin-bottom: 0.5rem;">AI/ML</h3>
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem;">Specialization</p>
            <p style="color: #b8b8b8; font-size: 0.9rem;">Focus Area</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Experience Section
    st.markdown('<h2 class="section-title">Experience</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 0.5rem;">Data Science & AI/ML Intern</h3>
        <h4 style="color: #ff6b9d; margin-bottom: 1rem;">Alpha IT Managed Services, Mohali</h4>
        <p style="color: #b8b8b8; line-height: 1.6;">
            Gained hands-on experience in building and deploying machine learning models, working with NLP techniques, and 
            understanding deep learning concepts. Contributed to real-world data processing, model training, and performance 
            evaluation workflows.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Skills Preview
    st.markdown('<h2 class="section-title">Skills Overview</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1rem;">Technical Skills</h3>
        </div>
        """, unsafe_allow_html=True)
        
        skills_data = [("Python", 0.9), ("Machine Learning", 0.85), ("Data Analysis", 0.88)]
        for skill, level in skills_data:
            st.markdown(f"""
            <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
                <strong style="color: #ff6b9d; font-weight: 700;">{skill}</strong> - 
                <span style="color: #ffffff; font-weight: 600;">{int(level*100)}%</span>
            </p>
            """, unsafe_allow_html=True)
            st.progress(level)
    
    with col2:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1rem;">Tools & Platforms</h3>
            <div style="color: #ffffff; line-height: 2;">
                <div>📊 NumPy, Pandas, Matplotlib, Seaborn</div>
                <div>🤖 Scikit-learn, ChatGPT API</div>
                <div>🌐 Django, FastAPI, Streamlit</div>
                <div>💻 Jupyter Notebook, VS Code, GitHub</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Featured Projects
    st.markdown('<h2 class="section-title">Featured Projects</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="project-card">
            <h3 style="color: #ffffff; margin-bottom: 1rem;">🛒 Market Basket Analysis</h3>
            <p style="color: #b8b8b8; line-height: 1.6;">
                AI-assisted Market Basket Analysis application using Apriori algorithm with interactive Streamlit UI.
            </p>
            <div style="margin-top: 1rem;">
                <span style="background: rgba(255, 107, 157, 0.2); color: #ff6b9d; padding: 0.3rem 0.8rem; border-radius: 15px; font-size: 0.8rem; margin-right: 0.5rem;">Python</span>
                <span style="background: rgba(255, 107, 157, 0.2); color: #ff6b9d; padding: 0.3rem 0.8rem; border-radius: 15px; font-size: 0.8rem;">Streamlit</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="project-card">
            <h3 style="color: #ffffff; margin-bottom: 1rem;">🏠 House Price Prediction</h3>
            <p style="color: #b8b8b8; line-height: 1.6;">
                Complete ML app with authentication, price prediction model, and NLP chatbot using Streamlit.
            </p>
            <div style="margin-top: 1rem;">
                <span style="background: rgba(255, 107, 157, 0.2); color: #ff6b9d; padding: 0.3rem 0.8rem; border-radius: 15px; font-size: 0.8rem; margin-right: 0.5rem;">ML</span>
                <span style="background: rgba(255, 107, 157, 0.2); color: #ff6b9d; padding: 0.3rem 0.8rem; border-radius: 15px; font-size: 0.8rem;">NLP</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Quick Contact
    st.markdown('<h2 class="section-title">Get In Touch</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <p style="color: #b8b8b8; font-size: 1.1rem; text-align: center; margin-bottom: 2rem; line-height: 1.6;">
        Ready to collaborate? Let's connect and discuss opportunities in AI/ML and technology!
    </p>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.link_button("� Send Email", "mailto:sanjanaramgarhia@gmail.com", use_container_width=True)
    
    with col2:
        st.link_button("💼 LinkedIn", "https://www.linkedin.com/in/sanjana-ramgarhia-b95515257/", use_container_width=True)
    
    with col3:
        st.link_button("🐙 GitHub", "https://github.com/sanjanaramgarhia", use_container_width=True)

def show_about():
    # Experience Section
    st.markdown('<h2 class="section-title">Experience</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 0.5rem;">Data Science & AI/ML Intern</h3>
        <h4 style="color: #ff6b9d; margin-bottom: 1rem;">Alpha IT Managed Services, Mohali</h4>
        <p style="color: #b8b8b8; line-height: 1.6;">
            Gained hands-on experience in building and deploying machine learning models, working with NLP techniques, and 
            understanding deep learning concepts. Contributed to real-world data processing, model training, and performance 
            evaluation workflows.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Education Section
    st.markdown('<h2 class="section-title">Education</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d;">Swami Premanand Mahavidyalaya</h3>
            <p style="color: #ffffff; font-weight: 600;">Bachelor of Computer Application</p>
            <p style="color: #b8b8b8;">2022 - 2025 | Mukterian, India</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d;">Dasmesh Girls College (PSEB)</h3>
            <p style="color: #ffffff; font-weight: 600;">12th (Non-medical)</p>
            <p style="color: #b8b8b8;">2020 - 2022 | Mukterian, India</p>
            <p style="color: #b8b8b8;">Marks - 94%</p>
        </div>
        """, unsafe_allow_html=True)

def show_skills():
    st.markdown('<h2 class="section-title">Skills & Tools</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1rem;">Technical Skills</h3>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
            <strong style="color: #ff6b9d; font-weight: 700;">Python</strong> - 
            <span style="color: #ffffff; font-weight: 600;">90%</span>
        </p>
        """, unsafe_allow_html=True)
        st.progress(0.9)
        
        st.markdown("""
        <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
            <strong style="color: #ff6b9d; font-weight: 700;">Machine Learning</strong> - 
            <span style="color: #ffffff; font-weight: 600;">85%</span>
        </p>
        """, unsafe_allow_html=True)
        st.progress(0.85)
        
        st.markdown("""
        <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
            <strong style="color: #ff6b9d; font-weight: 700;">Data Analysis</strong> - 
            <span style="color: #ffffff; font-weight: 600;">88%</span>
        </p>
        """, unsafe_allow_html=True)
        st.progress(0.88)
        
        st.markdown("""
        <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
            <strong style="color: #ff6b9d; font-weight: 700;">Django & FastAPI</strong> - 
            <span style="color: #ffffff; font-weight: 600;">80%</span>
        </p>
        """, unsafe_allow_html=True)
        st.progress(0.8)
        
        st.markdown("""
        <p style="color: #ffffff; font-size: 1.1rem; font-weight: 500; margin-bottom: 0.5rem;">
            <strong style="color: #ff6b9d; font-weight: 700;">Power BI and Tableau</strong> - 
            <span style="color: #ffffff; font-weight: 600;">85%</span>
        </p>
        """, unsafe_allow_html=True)
        st.progress(0.85)
    
    with col2:
        st.markdown("""
        <div class="skill-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1rem;">Tools & Platforms</h3>
            <div style="color: #ffffff; line-height: 2;">
                <div>📊 NumPy, Pandas, Matplotlib, Seaborn</div>
                <div>🤖 Scikit-learn, ChatGPT API</div>
                <div>🌐 Django, FastAPI, Streamlit</div>
                <div>💻 Jupyter Notebook, VS Code, GitHub</div>
                <div>📈 Power BI, Tableau, Microsoft Excel</div>
                <div>🔧 AI Assistant Debugging & Code Generation</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def show_projects():
    st.markdown('<h2 class="section-title">Projects</h2>', unsafe_allow_html=True)
    
    # Project 1 - House Price Prediction
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 1rem;">🏠 AI-Powered House Price Prediction App</h3>
        <p style="color: #b8b8b8; line-height: 1.6;">
            Developed a complete ML app with authentication, price prediction model, and an NLP chatbot. 
            Used Streamlit for UI and deployed the model for real-time user interaction.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.markdown("""
        <p style="color: #ffffff; font-size: 1rem; font-weight: 500;">
            <strong style="color: #ff6b9d; font-weight: 700;">Tech Stack:</strong> 
            <span style="color: #ffffff;">ML, NLP, Streamlit, Python, Authentication</span>
        </p>
        """, unsafe_allow_html=True)
    with col2:
        st.link_button("View on GitHub", "https://github.com/sanjanaramgarhia/Advanced_house_price_prediction_app")
    with col3:
        st.link_button("🚀 View Live", "https://advancedhousepricepredictionapp-kudjntvmqcds6fpztfx6x8.streamlit.app/")
    
    # Project 2 - Health Project Supervised
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 1rem;">🏥 Health Project Supervised</h3>
        <p style="color: #b8b8b8; line-height: 1.6;">
            A comprehensive health monitoring and prediction system using supervised machine learning algorithms. 
            Built with advanced data analysis techniques to provide health insights and predictive analytics.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.markdown("""
        <p style="color: #ffffff; font-size: 1rem; font-weight: 500;">
            <strong style="color: #ff6b9d; font-weight: 700;">Tech Stack:</strong> 
            <span style="color: #ffffff;">Supervised ML, Python, Data Analysis, Streamlit</span>
        </p>
        """, unsafe_allow_html=True)
    with col2:
        st.link_button("View on GitHub", "https://github.com/sanjanaramgarhia/health_project_supervised")
    with col3:
        st.link_button("🚀 View Live", "https://healthprojectsupervised-2dmzkvuxlskrpejezvkkwy.streamlit.app/")

    # Project 3 - Market Basket Analysis
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 1rem;">🛒 Market Basket Analysis Application</h3>
        <p style="color: #b8b8b8; line-height: 1.6;">
            Built an AI-assisted Market Basket Analysis application using the Apriori algorithm with an interactive Streamlit UI. 
            Integrated a chatbot and prediction sections to help users explore association rules and purchasing patterns in real time.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.markdown("""
        <p style="color: #ffffff; font-size: 1rem; font-weight: 500;">
            <strong style="color: #ff6b9d; font-weight: 700;">Tech Stack:</strong> 
            <span style="color: #ffffff;">Python, Apriori Algorithm, Streamlit, AI Chatbot</span>
        </p>
        """, unsafe_allow_html=True)
    with col2:
        st.link_button("View on GitHub", "https://github.com/sanjanaramgarhia/Market_Basket_analysis")
    with col3:
        st.link_button("🚀 View Live", "https://marketbasketanalysis-ygugbbbmmxwzr9g4reoc7c.streamlit.app/")
    
    # Project – Internal RAG-Based Company Chatbot
    st.markdown("""
    <div class="project-card">
        <h3 style="color: #ffffff; margin-bottom: 1rem;">🤖 Internal RAG-Based Company Chatbot</h3>
        <p style="color: #b8b8b8; line-height: 1.6;">
            Designed and implemented an end-to-end Retrieval-Augmented Generation (RAG) pipeline to build a personalized
            chatbot for internal organizational data. The system ingests structured company training information such as
            course names, duration, fees, and trainer details, processes the data through cleaning and chunking, and converts
            it into vector embeddings for efficient semantic search.
        </p>
        <p style="color: #b8b8b8; line-height: 1.6;">
            During query time, user questions are embedded and matched against the vector database to retrieve the most
            relevant context, which is then injected into a large language model prompt to generate accurate, context-aware
            responses. This approach ensures that the chatbot answers strictly based on company data while remaining
            scalable, maintainable, and suitable for internal knowledge access.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        st.markdown("""
        <p style="color: #ffffff; font-size: 1rem; font-weight: 500;">
            <strong style="color: #ff6b9d; font-weight: 700;">Tech Stack:</strong>
            <span style="color: #ffffff;">
                Python, RAG Pipeline, FastAPI, Streamlit, Vector Database, Embeddings, LLMs
            </span>
        </p>
        """, unsafe_allow_html=True)
    
    with col2:
        st.link_button(
            "View on GitHub",
            "https://github.com/sanjanaramgarhia/RAG-Application"
        )
    
    with col3:
        st.link_button(
            "🚀 View Live",
            "https://rag-application-a7qxar75zjwjjfuccvsehq.streamlit.app/"
        )

    
    
def show_contact():
    st.markdown('<h2 class="section-title">Get In Touch</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="contact-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1.5rem;">Send a Message</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Initialize contact form state
        if 'contact_submitted' not in st.session_state:
            st.session_state.contact_submitted = False
        
        with st.form("contact_form"):
            st.markdown("""
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem; margin-bottom: 0.5rem;">
                Your Name <span style="color: #ff6b9d;">*</span>
            </p>
            """, unsafe_allow_html=True)
            name = st.text_input("", placeholder="Enter your full name", label_visibility="collapsed")
            
            st.markdown("""
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem; margin-bottom: 0.5rem;">
                Your Email <span style="color: #ff6b9d;">*</span>
            </p>
            """, unsafe_allow_html=True)
            email = st.text_input("", placeholder="your.email@example.com", label_visibility="collapsed")
            
            st.markdown("""
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem; margin-bottom: 0.5rem;">
                Subject <span style="color: #ff6b9d;">*</span>
            </p>
            """, unsafe_allow_html=True)
            subject = st.text_input("", placeholder="What's this about?", label_visibility="collapsed")
            
            st.markdown("""
            <p style="color: #ffffff; font-weight: 600; font-size: 1rem; margin-bottom: 0.5rem;">
                Your Message <span style="color: #ff6b9d;">*</span>
            </p>
            """, unsafe_allow_html=True)
            message = st.text_area("", height=100, placeholder="Tell me about your project or inquiry...", label_visibility="collapsed")
            
            submitted = st.form_submit_button("Send Message")
            
            if submitted:
                if name and email and subject and message:
                    st.session_state.contact_submitted = True
                    st.success(f"Thank you {name}! Your message has been sent successfully. I'll get back to you at {email} soon.")
                    st.balloons()
                else:
                    st.error("Please fill in all fields to send your message.")
        
        if st.session_state.contact_submitted:
            if st.button("Send Another Message"):
                st.session_state.contact_submitted = False
                st.rerun()
    
    with col2:
        st.markdown("""
        <div class="contact-card">
            <h3 style="color: #ff6b9d; margin-bottom: 1.5rem;">Connect With Me</h3>
            <p style="color: #b8b8b8; font-size: 1rem; margin-bottom: 2rem; line-height: 1.6;">
                Let's connect and discuss opportunities, collaborations, or just have a chat about AI/ML and technology!
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Professional contact links with better spacing
        st.markdown("""
        <div style="margin-bottom: 1rem;">
            <p style="color: #ffffff; font-size: 1rem; font-weight: 500; margin-bottom: 0.5rem;">
                <strong style="color: #ff6b9d;">📧 Email:</strong>
            </p>
            <p style="color: #b8b8b8; font-size: 0.9rem; margin-bottom: 1rem;">
                sanjanaramgarhia@gmail.com
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.link_button(
            "📧 Send Email", 
            "mailto:sanjanaramgarhia@gmail.com",
            use_container_width=True
        )
        
        st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
        
        st.link_button(
            "💼 LinkedIn Profile", 
            "https://www.linkedin.com/in/sanjana-ramgarhia-b95515257/",
            use_container_width=True
        )
        
        st.markdown("<div style='margin: 1rem 0;'></div>", unsafe_allow_html=True)
        
        st.link_button(
            "🐙 GitHub Profile", 
            "https://github.com/sanjanaramgarhia",
            use_container_width=True
        )

if __name__ == "__main__":
    main()
