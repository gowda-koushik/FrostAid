

import streamlit as st


def load_styles():
    st.markdown("""
    <style>
        /* MAIN APPLICATION */
        .stApp {
            background: #080e18;
            color: #e8f1fa;
        }

        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 2.5rem;
            max-width: 1500px;
        }

        /* SIDEBAR */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0d1726, #091321);
            border-right: 1px solid #1b2c40;
        }

        [data-testid="stSidebar"] * {
            color: #dce8f5;
        }

        /* BRANDING */
        .brand {
            font-size: 29px;
            font-weight: 850;
            letter-spacing: 2px;
            color: #eaf6ff;
        }

        .brand span {
            color: #35c8f2;
        }

        .subtitle {
            color: #8298b2;
            font-size: 11px;
            letter-spacing: 1.5px;
        }

        /* HEADINGS */
        h1, h2, h3, h4 {
            color: #edf6ff !important;
            letter-spacing: 0.3px;
        }

        h3 {
            font-weight: 700;
        }

        /* TOP HEADER */
        .top-panel {
            background: linear-gradient(110deg, #10243a, #101a2a);
            border: 1px solid #23405a;
            border-radius: 16px;
            padding: 28px;
            margin-bottom: 25px;
            box-shadow: 0 8px 25px rgba(0,0,0,0.18);
        }

        .top-panel h1 {
            margin: 0;
            font-size: 32px;
        }

        .top-panel p {
            color: #9db3ca;
            margin-bottom: 0;
        }

        /* METRIC CARDS */
        .metric-card {
            background: linear-gradient(145deg, #122238, #0e1928);
            border: 1px solid #263e57;
            border-radius: 14px;
            padding: 21px;
            min-height: 130px;
            box-shadow: 0 5px 18px rgba(0,0,0,0.18);
            transition: all 0.2s ease;
        }

        .metric-card:hover {
            border-color: #35c8f2;
            transform: translateY(-3px);
            box-shadow: 0 8px 22px rgba(53,200,242,0.10);
        }

        .metric-label {
            color: #91a8c1;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1.4px;
            text-transform: uppercase;
        }

        .metric-value {
            font-size: 34px;
            font-weight: 800;
            margin-top: 13px;
            color: #eff8ff;
        }

        .metric-note {
            color: #7892ad;
            font-size: 12px;
            margin-top: 5px;
        }

        /* SECTION LABELS */
        .section-label {
            color: #35c8f2;
            font-size: 12px;
            letter-spacing: 1.8px;
            font-weight: 800;
            margin: 30px 0 15px 0;
        }

        /* INFORMATION PANELS */
        .status-panel {
            background: linear-gradient(145deg, #122238, #0e1928);
            border: 1px solid #263e57;
            border-radius: 14px;
            padding: 21px;
            margin-bottom: 12px;
            box-shadow: 0 5px 18px rgba(0,0,0,0.15);
        }

        .status-panel h4 {
            font-size: 16px;
            font-weight: 700;
        }

        .status-dot {
            color: #f5b942;
            font-size: 13px;
        }

        /* STREAMLIT METRICS */
        div[data-testid="stMetric"] {
            background: #101c2c;
            border: 1px solid #263e57;
            padding: 17px;
            border-radius: 13px;
        }

        [data-testid="stMetricValue"] {
            color: #edf6ff;
        }

        /* DIVIDERS */
        hr {
            border-color: #20344a !important;
            opacity: 0.8;
        }

        /* BUTTONS */
        .stButton > button {
            background: #102b40;
            color: #35c8f2;
            border: 1px solid #28617b;
            border-radius: 9px;
            font-weight: 700;
            transition: all 0.2s ease;
        }

        .stButton > button:hover {
            background: #17415b;
            border-color: #35c8f2;
            color: #ffffff;
        }

        /* INPUT FIELDS */
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stTextArea"] textarea {
            background: #101c2c;
            color: #e8f1fa;
            border: 1px solid #263e57;
            border-radius: 8px;
        }

        /* EXPANDERS */
        [data-testid="stExpander"] {
            background: #101c2c;
            border: 1px solid #263e57;
            border-radius: 10px;
        }

        /* TABLES */
        [data-testid="stDataFrame"] {
            border: 1px solid #263e57;
            border-radius: 10px;
            overflow: hidden;
        }

        /* HIDE FOOTER */
        footer {
            visibility: hidden;
        }
    </style>
    """, unsafe_allow_html=True)
