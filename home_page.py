import base64
from io import BytesIO
import streamlit as st
from pathlib import Path
from PIL import Image, ImageOps


def _image_to_base64(image_path: Path, size=(420, 420)) -> str:
    img = Image.open(image_path).convert("RGB")
    img = ImageOps.fit(img, size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.15))
    buf = BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return base64.b64encode(buf.getvalue()).decode("utf-8")


def _render_html(html: str):
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


def show_home_page():
    # --- Resolve Image Paths ---
    base_path = Path(__file__).parent / "assets"
    developer_img = base_path / "Jawad.jpeg"
    tech_imgs = {
        "Python": base_path / "python.png",
        "NumPy": base_path / "numpy.png",
        "Scikit-Learn": base_path / "scikit-learn.png",
        "Pandas": base_path / "pandas.png",
        "Streamlit": base_path / "streamlit.png",
    }

    # --- Custom CSS ---
    st.markdown("""
        <style>
        @keyframes gradientFlow {
            0% {background-position: 0% 50%;}
            50% {background-position: 100% 50%;}
            100% {background-position: 0% 50%;}
        }
        .main {
            background: linear-gradient(120deg, #e3f2fd, #e8f5e9, #fff3e0);
            background-size: 300% 300%;
            animation: gradientFlow 10s ease infinite;
            font-family: 'Poppins', sans-serif;
            color: #333;
        }
        /* --- Red Header Bar --- */
        .header-bar {
            width: 100%;
            background: linear-gradient(90deg, #b71c1c, #d32f2f, #f44336);
            color: white;
            padding: 25px 20px;
            text-align: center;
            border-radius: 0 0 20px 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        .header-title {
            font-size: 40px;
            font-weight: 700;
            margin-bottom: 5px;
            letter-spacing: 0.5px;
        }
        .header-subtitle {
            font-size: 18px;
            font-weight: 400;
            color: #fff8f8;
        }
        h1, h2 {
            text-align: center;
            color: #b71c1c;
            font-weight: 700;
        }
        h1 {
            font-size: 48px;
            margin-top: 25px;
            margin-bottom: 0px;
        }
        h2 {
            font-size: 32px;
            margin-top: 45px;
        }
        .subtitle {
            text-align: center;
            color: #555;
            font-size: 20px;
            margin-bottom: 20px;
        }
        .glass {
            background: rgba(255,255,255,0.82);
            backdrop-filter: blur(12px);
            border-radius: 22px;
            padding: 30px 38px;
            margin: 22px auto;
            width: 85%;
            box-shadow: 0 6px 25px rgba(0,0,0,0.12);
        }
        .intro {
            text-align: justify;
            font-size: 17.5px;
            color: #222;
            line-height: 1.85;
        }
        .highlight {
            color: #d32f2f;
            font-weight: 700;
        }
        .divider {
            height: 3px;
            width: 180px;
            background: linear-gradient(to right, #e53935, #ef5350);
            border-radius: 5px;
            margin: 12px auto 26px;
        }
        /* --- Developer Profile --- */
        .profile-wrap {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin-bottom: 20px;
        }
        .profile-img {
            width: 210px;
            height: 210px;
            border-radius: 50%;
            object-fit: cover;
            object-position: center 15%;
            border: 5px solid #ffffff;
            box-shadow: 0 8px 24px rgba(183, 28, 28, 0.25);
        }
        .dev-name {
            font-size: 28px;
            font-weight: 700;
            color: #b71c1c;
            margin-top: 16px;
            margin-bottom: 4px;
            text-align: center;
        }
        .dev-role {
            font-size: 16px;
            font-weight: 500;
            color: #444;
            text-align: center;
            margin-bottom: 18px;
        }
        .pill-container {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 10px;
            margin-top: 22px;
        }
        .pill {
            background: linear-gradient(135deg, #ffebee, #ffffff);
            border: 1px solid #ef9a9a;
            color: #b71c1c;
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 14px;
            font-weight: 600;
            box-shadow: 0 2px 6px rgba(0,0,0,0.06);
        }
        /* --- Project Development Grid --- */
        .dev-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 18px;
            margin-top: 20px;
        }
        .dev-card {
            background: #ffffff;
            border-left: 5px solid #d32f2f;
            border-radius: 14px;
            padding: 18px 20px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.08);
        }
        .dev-card-title {
            font-size: 16px;
            font-weight: 700;
            color: #b71c1c;
            margin-bottom: 6px;
        }
        .dev-card-text {
            font-size: 14.5px;
            color: #333;
            line-height: 1.65;
        }
        .metrics-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 22px;
            background: #ffffff;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 3px 12px rgba(0,0,0,0.07);
        }
        .metrics-table th {
            background: #d32f2f;
            color: #ffffff;
            padding: 11px 14px;
            text-align: left;
            font-size: 15px;
        }
        .metrics-table td {
            padding: 10px 14px;
            border-bottom: 1px solid #f0f0f0;
            font-size: 14.5px;
            color: #222;
        }
        .metrics-table tr:last-child td {
            border-bottom: none;
        }
        .metrics-table tr.best-row {
            background: #fff5f5;
            font-weight: 600;
        }
        .footer {
            text-align: center;
            margin-top: 55px;
            margin-bottom: 20px;
            font-size: 15px;
            color: #444;
            background: rgba(255,255,255,0.78);
            border-radius: 14px;
            padding: 16px 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.06);
            width: 75%;
            margin-left: auto;
            margin-right: auto;
        }
        .center-image {
            display: flex;
            justify-content: center;
        }

        /* --- Sidebar Navigation Fix --- */
        section[data-testid="stSidebar"] [data-testid="stSidebarNav"] {
            align-items: flex-start !important;
            padding-left: 12px !important;
        }
        section[data-testid="stSidebar"] svg,
        section[data-testid="stSidebar"] span {
            justify-content: flex-start !important;
            text-align: left !important;
            align-items: center !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # --- Header Bar ---
    _render_html("""
        <div class='header-bar'>
            <div class='header-title'>🧠 Emotion Detection Using ML &amp; Deep Learning</div>
            <div class='header-subtitle'>AI-Powered Text Emotion Classification System • Python, NLP &amp; Streamlit</div>
        </div>
    """)

    # --- Title ---
    _render_html("<h1>Emotion Detection System</h1>")
    _render_html("<div class='subtitle'>Experience AI that understands human emotions from text ✨</div>")
    _render_html("<div class='divider'></div>")

    # --- Project Overview Section ---
    _render_html("""
        <div class='glass'>
            <div class='intro'>
                Welcome to the <span class='highlight'>Emotion Detection System</span> —
                an AI-powered NLP platform that analyzes human emotions from text using Machine Learning and Deep Learning techniques.
                The system classifies text into six core emotional states:
                <b>Joy, Sadness, Anger, Fear, Love,</b> and <b>Surprise</b>, helping uncover the writer’s underlying emotional tone.
                <br><br>
                Built end-to-end with <b>Python</b>, <b>Scikit-learn</b>, <b>Keras/TensorFlow</b>, <b>NLTK</b>, and deployed via <b>Streamlit</b>,
                this application combines real-time prediction, exploratory dataset visualizations, and model evaluation metrics in one interactive interface.
            </div>
        </div>
    """)

    # --- About the Developer Section ---
    _render_html("<h2>About the Developer</h2>")
    _render_html("<div class='divider'></div>")

    if developer_img.exists():
        img_b64 = _image_to_base64(developer_img)
        profile_html = f"""
            <div class='profile-wrap'>
                <img src='data:image/jpeg;base64,{img_b64}' alt='Jawad Sheikh' class='profile-img' />
                <div class='dev-name'>Jawad Sheikh</div>
                <div class='dev-role'>Software Engineering Graduate • Software Developer at Idiosol Technologies</div>
            </div>
        """
    else:
        st.warning(f"Profile image not found: {developer_img.name}")
        profile_html = """
            <div class='profile-wrap'>
                <div class='dev-name'>Jawad Sheikh</div>
                <div class='dev-role'>Software Engineering Graduate • Software Developer at Idiosol Technologies</div>
            </div>
        """

    _render_html(f"""
        <div class='glass'>
            {profile_html}
            <div class='intro'>
                Hi! I'm a Software Engineering graduate with a strong passion for Artificial Intelligence and emerging technologies. My primary interests include Artificial Intelligence, Machine Learning, Deep Learning, and Data Science. I enjoy exploring intelligent systems and developing innovative solutions to real-world problems.
                <br><br>
                I have hands-on experience with Python and AI/ML technologies, including TensorFlow, Keras, Scikit-learn, OpenCV, Pandas, and NumPy. I have worked on projects involving Computer Vision, Natural Language Processing, Image Classification, and Predictive Modeling, applying machine learning techniques to practical challenges.
                <br><br>
                Currently, I'm working as a Software Developer at Idiosol Technologies, where I develop software solutions and work with database architecture and automation. I'm continuously expanding my knowledge of AI, exploring new technologies, contributing to projects, and working toward becoming an AI Engineer and researcher.
            </div>
            <div class='pill-container'>
                <span class='pill'>Python</span>
                <span class='pill'>TensorFlow</span>
                <span class='pill'>Keras</span>
                <span class='pill'>Scikit-learn</span>
                <span class='pill'>OpenCV</span>
                <span class='pill'>Pandas</span>
                <span class='pill'>NumPy</span>
                <span class='pill'>NLP</span>
                <span class='pill'>Computer Vision</span>
                <span class='pill'>Deep Learning</span>
                <span class='pill'>Database Architecture</span>
                <span class='pill'>Automation</span>
            </div>
        </div>
    """)

    # --- Project Development Section ---
    _render_html("<h2>Project Development Overview</h2>")
    _render_html("<div class='divider'></div>")

    _render_html("""
        <div class='glass'>
            <div class='intro'>
                This project was developed step-by-step from raw text data to an interactive web application,
                comparing classical <span class='highlight'>Machine Learning</span> algorithms against a
                <span class='highlight'>Deep Learning (LSTM)</span> sequence model in
                <code>Emotions Classification using ML and DL.ipynb</code>:
            </div>
            <div class='dev-grid'>
                <div class='dev-card'>
                    <div class='dev-card-title'>1️⃣ Dataset &amp; EDA</div>
                    <div class='dev-card-text'>
                        Trained on <b>16,000</b> labeled comments (<code>train.txt</code>) across 6 emotions:
                        Joy (5,362), Sadness (4,666), Anger (2,159), Fear (1,937), Love (1,304), and Surprise (572),
                        explored with bar/pie charts, length distributions, boxplots, and word clouds.
                    </div>
                </div>
                <div class='dev-card'>
                    <div class='dev-card-title'>2️⃣ NLP Preprocessing</div>
                    <div class='dev-card-text'>
                        Raw comments are cleaned by removing non-alphabetic characters, lowercasing,
                        filtering English stopwords via <b>NLTK</b>, and applying <b>Porter Stemming</b>
                        to normalize words before vectorization.
                    </div>
                </div>
                <div class='dev-card'>
                    <div class='dev-card-title'>3️⃣ Feature Engineering</div>
                    <div class='dev-card-text'>
                        For classical ML, text is converted using <b>TF-IDF Vectorization</b>.
                        For Deep Learning, text is integer-encoded and padded to sequences
                        (<code>vocab_size=11,000</code>, <code>max_len=300</code>).
                    </div>
                </div>
                <div class='dev-card'>
                    <div class='dev-card-title'>4️⃣ Model Training &amp; App</div>
                    <div class='dev-card-text'>
                        Multiple ML classifiers and a Keras <b>LSTM</b> network
                        (Embedding → Dropout → LSTM(128) → Dense(64, sigmoid) → Softmax(6) with Adam &amp; EarlyStopping)
                        were trained, serialized, and integrated into this multi-page <b>Streamlit</b> app.
                    </div>
                </div>
            </div>
            <table class='metrics-table'>
                <thead>
                    <tr>
                        <th>Model</th>
                        <th>Approach</th>
                        <th>Accuracy</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Multinomial Naive Bayes</td>
                        <td>TF-IDF + Classical ML</td>
                        <td>65.50%</td>
                    </tr>
                    <tr>
                        <td>Support Vector Machine (SVM)</td>
                        <td>TF-IDF + Classical ML</td>
                        <td>81.91%</td>
                    </tr>
                    <tr>
                        <td>Logistic Regression (Deployed in Predictor)</td>
                        <td>TF-IDF + Classical ML</td>
                        <td>82.94%</td>
                    </tr>
                    <tr>
                        <td>Random Forest</td>
                        <td>TF-IDF + Classical ML</td>
                        <td>84.72%</td>
                    </tr>
                    <tr class='best-row'>
                        <td>LSTM Neural Network</td>
                        <td>Embedding + Deep Learning (Epoch 1 val)</td>
                        <td>97.84% (val_loss: 0.0605)</td>
                    </tr>
                </tbody>
            </table>
        </div>
    """)

    # --- Technologies Section ---
    _render_html("<h2>Languages &amp; Libraries Used</h2>")
    _render_html("<div class='divider'></div>")
    tech_cols = st.columns(5)
    for i, (name, img_path) in enumerate(tech_imgs.items()):
        with tech_cols[i]:
            if img_path.exists():
                st.image(str(img_path), caption=name, width=90)
            else:
                st.markdown(f"**{name}**<br><small>(image missing)</small>", unsafe_allow_html=True)

    # --- Footer ---
    _render_html("""
        <div class='footer'>
            Developed with ❤️ by <b>Jawad Sheikh</b> • Software Developer at Idiosol Technologies<br>
            Built with <b>Streamlit</b>, <b>Machine Learning</b> &amp; <b>Deep Learning</b>
        </div>
    """)
