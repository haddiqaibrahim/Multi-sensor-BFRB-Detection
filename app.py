"""
BFRB Detection System - Enhanced UI
Smart Detection of Body-Focused Repetitive Behaviors
Student: Haddiqa Ibrahim | Roll No: F24BDATS1M02014
The Islamia University of Bahawalpur
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import pickle
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="BFRB Detection System",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Enhanced Custom CSS
st.markdown("""
<style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main background with animated gradient */
    .main {
        background: linear-gradient(-45deg, #667eea, #764ba2, #f093fb, #4facfe);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
        margin: auto;
    }
    
    /* Enhanced Header */
    .header-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 3rem 2rem;
        border-radius: 25px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.2);
        text-align: center;
        margin-bottom: 2.5rem;
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    .header-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
        animation: pulse 2s ease-in-out infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    .header-title {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.5rem 0;
        letter-spacing: -1px;
    }
    
    .header-subtitle {
        color: #555;
        font-size: 1.2rem;
        font-weight: 500;
        margin: 1rem 0;
    }
    
    .header-info {
        color: #888;
        font-size: 0.95rem;
        margin-top: 1rem;
        padding-top: 1rem;
        border-top: 2px solid #e0e0e0;
    }
    
    /* Centered Tab Navigation */
    .stTabs {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        margin-bottom: 2rem;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 15px;
        justify-content: center;
        background: transparent;
        padding: 0;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        padding: 0 2.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 15px;
        font-weight: 600;
        font-size: 1.1rem;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        box-shadow: 0 8px 25px rgba(245, 87, 108, 0.5);
    }
    
    /* Content Cards */
    .content-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 2.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        margin: 1.5rem 0;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    /* Input Fields */
    .stNumberInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e0e0e0;
        padding: 0.9rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Input Labels */
    .stNumberInput > label {
        font-weight: 600;
        color: #333;
        font-size: 0.95rem;
    }
    
    /* Buttons */
    .stButton {
        display: flex;
        justify-content: center;
        margin: 1.5rem 0;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 1rem 3rem;
        font-weight: 700;
        font-size: 1.2rem;
        transition: all 0.3s ease;
        width: 100%;
        max-width: 400px;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        text-transform: uppercase;
        letter-spacing: 1px;
        margin: auto;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.6);
    }
    
    /* File Uploader */
    .stFileUploader {
        background: white;
        padding: 2rem;
        border-radius: 20px;
        border: 3px dashed #667eea;
        transition: all 0.3s ease;
    }
    
    .stFileUploader:hover {
        border-color: #764ba2;
        background: rgba(102, 126, 234, 0.05);
    }
    
    /* Result Cards */
    .result-success {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 3rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 15px 40px rgba(79, 172, 254, 0.5);
        animation: slideIn 0.5s ease;
    }
    
    .result-warning {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 3rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 15px 40px rgba(245, 87, 108, 0.5);
        animation: slideIn 0.5s ease;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .result-title {
        font-size: 2.5rem;
        margin: 0;
        font-weight: 800;
    }
    
    .result-percentage {
        font-size: 4rem;
        margin: 1rem 0;
        font-weight: 900;
    }
    
    .result-label {
        font-size: 1.1rem;
        opacity: 0.95;
        font-weight: 500;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
    }
    
    /* Info/Warning Boxes */
    .stAlert {
        border-radius: 15px;
        border: none;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 2rem 0;
    }
    
    /* Footer */
    .footer {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        text-align: center;
        color: #666;
        margin-top: 3rem;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
    }
    
    .footer-title {
        font-weight: 700;
        color: #333;
        font-size: 1.1rem;
    }
    
    /* DataFrames */
    .dataframe {
        border-radius: 12px;
        overflow: hidden;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(102, 126, 234, 0.1);
        border-radius: 12px;
        font-weight: 600;
    }
    
    /* Plotly Charts */
    .js-plotly-plot {
        border-radius: 15px;
    }
</style>
""", unsafe_allow_html=True)

# Load model
@st.cache_resource
def load_model():
    try:
        with open('bfrb_random_forest_model.pkl', 'rb') as f:
            model = pickle.load(f)
        with open('scaler.pkl', 'rb') as f:
            scaler = pickle.load(f)
        with open('feature_names.pkl', 'rb') as f:
            feature_names = pickle.load(f)
        return model, scaler, feature_names
    except:
        return None, None, None

model, scaler, feature_names = load_model()

# Feature preparation function
def prepare_features(acc_x, acc_y, acc_z, rot_w, rot_x, rot_y, rot_z, thm_1, thm_2, thm_3, thm_4, thm_5):
    features = {
        'acc_x': acc_x, 'acc_y': acc_y, 'acc_z': acc_z,
        'rot_w': rot_w, 'rot_x': rot_x, 'rot_y': rot_y, 'rot_z': rot_z,
        'thm_1': thm_1, 'thm_2': thm_2, 'thm_3': thm_3, 'thm_4': thm_4, 'thm_5': thm_5
    }
    
    features['acc_magnitude'] = np.sqrt(acc_x**2 + acc_y**2 + acc_z**2)
    sensor_values = [acc_x, acc_y, acc_z, rot_w, rot_x, rot_y, rot_z, thm_1, thm_2, thm_3, thm_4, thm_5]
    features['sensor_mean'] = np.mean(sensor_values)
    features['sensor_std'] = np.std(sensor_values)
    features['sensor_max'] = np.max(sensor_values)
    features['sensor_min'] = np.min(sensor_values)
    features['sensor_range'] = features['sensor_max'] - features['sensor_min']
    
    return features

# Header
st.markdown("""
<div class='header-container'>
    <div class='header-icon'>🧠</div>
    <h1 class='header-title'>BFRB Detection System</h1>
    <p class='header-subtitle'>Smart Detection of Body-Focused Repetitive Behaviors Using Multi-Sensor Data</p>
    <div class='header-info'>
        Developed by <b>Haddiqa Ibrahim</b> (F24BDATS1M02014) • The Islamia University of Bahawalpur
    </div>
</div>
""", unsafe_allow_html=True)

# Check model status
if model is None:
    st.error("⚠️ Model files not found. Please ensure all model files are in the correct location.")
    st.stop()

# Main prediction interface with centered tabs
tab1, tab2 = st.tabs(["✍️  Manual Input", "📁  Upload CSV File"])

# ==================== MANUAL INPUT TAB ====================
with tab1:
    st.markdown("<div class='content-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-header'>📝 Enter Sensor Values</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**📱 Accelerometer**")
        st.caption("Acceleration in m/s²")
        acc_x = st.number_input("Acc X", value=0.0, format="%.4f", help="X-axis acceleration")
        acc_y = st.number_input("Acc Y", value=0.0, format="%.4f", help="Y-axis acceleration")
        acc_z = st.number_input("Acc Z", value=9.81, format="%.4f", help="Z-axis (gravity)")
    
    with col2:
        st.markdown("**🔄 Rotation**")
        st.caption("Quaternion components")
        rot_w = st.number_input("Rot W", value=1.0, format="%.4f", help="Scalar")
        rot_x = st.number_input("Rot X", value=0.0, format="%.4f", help="X component")
        rot_y = st.number_input("Rot Y", value=0.0, format="%.4f", help="Y component")
        rot_z = st.number_input("Rot Z", value=0.0, format="%.4f", help="Z component")
    
    with col3:
        st.markdown("**🌡️ Thermopile**")
        st.caption("Temperature sensors")
        thm_1 = st.number_input("Thermo 1", value=0.0, format="%.4f")
        thm_2 = st.number_input("Thermo 2", value=0.0, format="%.4f")
        thm_3 = st.number_input("Thermo 3", value=0.0, format="%.4f")
        thm_4 = st.number_input("Thermo 4", value=0.0, format="%.4f")
        thm_5 = st.number_input("Thermo 5", value=0.0, format="%.4f")
    
    st.markdown("---")
    
    # Center the button with better column ratio
    col1, col2, col3 = st.columns([1.5, 1, 1.5])
    with col2:
        if st.button("🎯 PREDICT BFRB", key="manual_predict"):
            with st.spinner("🔄 Analyzing sensor data..."):
                try:
                    features = prepare_features(
                        acc_x, acc_y, acc_z, rot_w, rot_x, rot_y, rot_z,
                        thm_1, thm_2, thm_3, thm_4, thm_5
                    )
                    
                    feature_df = pd.DataFrame([features])
                    for feat in feature_names:
                        if feat not in feature_df.columns:
                            feature_df[feat] = 0.0
                    
                    X_pred = feature_df[feature_names]
                    X_scaled = scaler.transform(X_pred)
                    
                    prediction = model.predict(X_scaled)[0]
                    probabilities = model.predict_proba(X_scaled)[0]
                    
                    st.markdown("---")
                    st.markdown("<h2 class='section-header'>🎯 Prediction Result</h2>", unsafe_allow_html=True)
                    
                    col1, col2 = st.columns([1, 1])
                    
                    with col1:
                        if prediction == 1:
                            st.markdown(f"""
                            <div class='result-warning'>
                                <h2 class='result-title'>⚠️ BFRB Detected</h2>
                                <p class='result-percentage'>{probabilities[1]*100:.1f}%</p>
                                <p class='result-label'>Confidence Level</p>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                            <div class='result-success'>
                                <h2 class='result-title'>✅ No BFRB Detected</h2>
                                <p class='result-percentage'>{probabilities[0]*100:.1f}%</p>
                                <p class='result-label'>Confidence Level</p>
                            </div>
                            """, unsafe_allow_html=True)
                    
                    with col2:
                        fig = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=probabilities[1] * 100,
                            title={'text': "BFRB Probability", 'font': {'size': 20, 'weight': 'bold'}},
                            gauge={
                                'axis': {'range': [None, 100], 'tickwidth': 2},
                                'bar': {'color': "#667eea", 'thickness': 0.8},
                                'bgcolor': "white",
                                'borderwidth': 3,
                                'bordercolor': "#e0e0e0",
                                'steps': [
                                    {'range': [0, 30], 'color': "#4facfe"},
                                    {'range': [30, 70], 'color': "#f39c12"},
                                    {'range': [70, 100], 'color': "#f5576c"}
                                ],
                                'threshold': {
                                    'line': {'color': "red", 'width': 5},
                                    'thickness': 0.8,
                                    'value': 50
                                }
                            }
                        ))
                        fig.update_layout(
                            height=350,
                            margin=dict(l=20, r=20, t=60, b=20),
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font={'size': 16}
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    
                    st.markdown("---")
                    st.markdown("### 📊 Detailed Probabilities")
                    prob_col1, prob_col2 = st.columns(2)
                    with prob_col1:
                        st.metric("✅ Non-BFRB", f"{probabilities[0]*100:.2f}%")
                    with prob_col2:
                        st.metric("⚠️ BFRB", f"{probabilities[1]*100:.2f}%")
                    
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
    
    st.markdown("</div>", unsafe_allow_html=True)

# ==================== FILE UPLOAD TAB ====================
with tab2:
    st.markdown("<div class='content-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-header'>📂 Upload CSV File</h2>", unsafe_allow_html=True)
    
    st.info("📋 **Required columns:** acc_x, acc_y, acc_z, rot_w, rot_x, rot_y, rot_z")
    st.info("📋 **Optional columns:** thm_1, thm_2, thm_3, thm_4, thm_5")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'], label_visibility="collapsed")
    
    if uploaded_file is not None:
        try:
            input_data = pd.read_csv(uploaded_file)
            st.success(f"✅ File uploaded! Found **{len(input_data)}** samples")
            
            with st.expander("👀 Preview Data (First 10 rows)"):
                st.dataframe(input_data.head(10), use_container_width=True)
            
            # Center the button with better column ratio
            col1, col2, col3 = st.columns([1.5, 1, 1.5])
            with col2:
                if st.button("🚀 RUN BATCH PREDICTION", key="batch_predict"):
                    with st.spinner("⏳ Processing predictions..."):
                        try:
                            required_cols = ['acc_x', 'acc_y', 'acc_z', 'rot_w', 'rot_x', 'rot_y', 'rot_z']
                            missing_cols = [col for col in required_cols if col not in input_data.columns]
                            
                            if missing_cols:
                                st.error(f"❌ Missing columns: {missing_cols}")
                            else:
                                predictions_list = []
                                probabilities_list = []
                                
                                progress_bar = st.progress(0)
                                for idx, row in input_data.iterrows():
                                    thm_cols = [f'thm_{i}' for i in range(1, 6)]
                                    thm_values = [row.get(col, 0.0) for col in thm_cols]
                                    
                                    features = prepare_features(
                                        row['acc_x'], row['acc_y'], row['acc_z'],
                                        row['rot_w'], row['rot_x'], row['rot_y'], row['rot_z'],
                                        thm_values[0], thm_values[1], thm_values[2],
                                        thm_values[3], thm_values[4]
                                    )
                                    
                                    feature_df = pd.DataFrame([features])
                                    for feat in feature_names:
                                        if feat not in feature_df.columns:
                                            feature_df[feat] = 0.0
                                    
                                    X_pred = feature_df[feature_names]
                                    X_scaled = scaler.transform(X_pred)
                                    
                                    pred = model.predict(X_scaled)[0]
                                    prob = model.predict_proba(X_scaled)[0]
                                    
                                    predictions_list.append(pred)
                                    probabilities_list.append(prob[1])
                                    
                                    progress_bar.progress((idx + 1) / len(input_data))
                                
                                progress_bar.empty()
                                
                                input_data['Prediction'] = predictions_list
                                input_data['BFRB_Probability'] = probabilities_list
                                input_data['Result'] = input_data['Prediction'].map({0: 'Non-BFRB', 1: 'BFRB'})
                                
                                st.success("✅ Prediction completed!")
                                
                                st.markdown("---")
                                st.markdown("### 📊 Summary Statistics")
                                col1, col2, col3, col4 = st.columns(4)
                                
                                bfrb_count = sum(predictions_list)
                                total_count = len(predictions_list)
                                
                                with col1:
                                    st.metric("📋 Total Samples", total_count)
                                with col2:
                                    st.metric("⚠️ BFRB Detected", bfrb_count)
                                with col3:
                                    st.metric("✅ Non-BFRB", total_count - bfrb_count)
                                with col4:
                                    st.metric("📈 Avg Probability", f"{np.mean(probabilities_list)*100:.1f}%")
                                
                                st.markdown("---")
                                st.markdown("### 📈 Results Visualization")
                                viz_col1, viz_col2 = st.columns(2)
                                
                                with viz_col1:
                                    pred_counts = input_data['Result'].value_counts()
                                    fig = px.pie(values=pred_counts.values, names=pred_counts.index,
                                               title='Prediction Distribution',
                                               color_discrete_sequence=['#4facfe', '#f5576c'],
                                               hole=0.4)
                                    fig.update_traces(textposition='inside', textinfo='percent+label',
                                                    textfont_size=14, marker=dict(line=dict(color='white', width=2)))
                                    fig.update_layout(height=350, font=dict(size=14, weight='bold'))
                                    st.plotly_chart(fig, use_container_width=True)
                                
                                with viz_col2:
                                    fig = px.histogram(input_data, x='BFRB_Probability',
                                                     title='Probability Distribution',
                                                     nbins=20,
                                                     color_discrete_sequence=['#667eea'])
                                    fig.update_layout(height=350, xaxis_title='BFRB Probability', 
                                                    yaxis_title='Count', font=dict(size=14))
                                    st.plotly_chart(fig, use_container_width=True)
                                
                                st.markdown("---")
                                st.markdown("### 📋 Detailed Results")
                                st.dataframe(input_data[['acc_x', 'acc_y', 'acc_z', 'Result', 'BFRB_Probability']], 
                                           use_container_width=True, height=300)
                                
                                csv = input_data.to_csv(index=False)
                                # Center download button
                                col1, col2, col3 = st.columns([1.5, 1, 1.5])
                                with col2:
                                    st.download_button(
                                        label="📥 DOWNLOAD RESULTS CSV",
                                        data=csv,
                                        file_name="bfrb_predictions.csv",
                                        mime="text/csv",
                                        use_container_width=True
                                    )
                        
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
        
        except Exception as e:
            st.error(f"❌ Error loading file: {e}")
    
    st.markdown("</div>", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class='footer'>
    <p class='footer-title'>🧠 BFRB Detection System</p>
    <p>Machine Learning Model: <b>Random Forest</b> • Accuracy: <b>51.35%</b></p>
    <p>Developed by <b>Haddiqa Ibrahim</b> (F24BDATS1M02014)</p>
    <p>BS Data Science, 3rd Semester • The Islamia University of Bahawalpur</p>
    <p>Supervised by <b>Mr. Sohail Sajid</b></p>
    <p style='margin-top: 1rem; opacity: 0.7;'>© 2026 | Built with Streamlit & Python ❤️</p>
</div>
""", unsafe_allow_html=True)
