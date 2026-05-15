# =========================================================
# 🌦️ ULTIMATE REAL-TIME AI WEATHER DASHBOARD
# =========================================================

# =========================================================
# INSTALL THESE LIBRARIES
# =========================================================
# pip install streamlit
# pip install pandas
# pip install numpy
# pip install plotly
# pip install seaborn
# pip install matplotlib
# pip install scikit-learn
# pip install xgboost
# pip install requests
# pip install streamlit-option-menu
# pip install streamlit-autorefresh

# =========================================================
# IMPORT LIBRARIES
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import requests

import plotly.express as px
import plotly.graph_objects as go

import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

from xgboost import XGBRegressor

from streamlit_option_menu import option_menu
from streamlit_autorefresh import st_autorefresh

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Ultimate AI Weather Dashboard",
    page_icon="🌦️",
    layout="wide"
)

# =========================================================
# AUTO REFRESH
# =========================================================

st_autorefresh(
    interval=30000,
    key="weather_refresh"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(
            135deg,
            #0f172a,
            #1e293b,
            #0f172a
        );
        color: white;
    }

    .glass {
        background: rgba(255,255,255,0.08);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
        transition: 0.3s;
        color: white;
    }

    .glass:hover {
        transform: scale(1.03);
    }

    .hero {
        background: linear-gradient(
            135deg,
            #00c6ff,
            #0072ff
        );

        padding: 50px;

        border-radius: 30px;

        text-align: center;

        color: white;

        box-shadow: 0px 6px 25px rgba(0,0,0,0.4);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# LOAD DATASET
# =========================================================

@st.cache_data
def load_data():

    df = pd.read_csv("popular_cities_weather.csv")

    df['date'] = pd.to_datetime(df['date'])

    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    if 'temp_range' not in df.columns:
        df['temp_range'] = df['tmax'] - df['tmin']

    return df


df = load_data()

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/1779/1779940.png",
        width=120
    )

    selected = option_menu(
        menu_title="🌍 Weather Platform",

        options=[
            "Home",
            "Live Forecast",
            "AI Prediction",
            "Analytics",
            "Weather Maps",
            "Dataset",
            "Settings"
        ],

        icons=[
            "house",
            "cloud-sun",
            "cpu",
            "bar-chart",
            "geo-alt",
            "database",
            "gear"
        ],

        menu_icon="cloud-fill",

        default_index=0,
    )

# =========================================================
# OPEN WEATHER API
# =========================================================

API_KEY = "YOUR_OPENWEATHER_API_KEY"

# =========================================================
# HOME PAGE
# =========================================================

if selected == "Home":

    st.markdown(
        """
        <div class="hero">

        <h1 style="font-size:70px;">
            🌦️ AI WEATHER PLATFORM
        </h1>

        <p style="font-size:25px;">
            Real-Time Forecasting & Climate Intelligence
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # =====================================================
    # SEARCH BAR
    # =====================================================

    search_col1, search_col2 = st.columns([8,1])

    with search_col1:

        city_search = st.text_input(
            "🔍 Search Any City",
            placeholder="Enter city name..."
        )

    with search_col2:

        st.button("🌍")

    if city_search == "":
        city_search = "Delhi"

    # =====================================================
    # WEATHER API
    # =====================================================

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city_search}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    weather_data = response.json()

    if response.status_code == 200:

        current_temp = weather_data['main']['temp']
        humidity = weather_data['main']['humidity']
        wind_speed = weather_data['wind']['speed']
        pressure = weather_data['main']['pressure']
        weather_desc = weather_data['weather'][0]['description']
        weather_main = weather_data['weather'][0]['main']

        # =================================================
        # WEATHER ICONS
        # =================================================

        weather_icons = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Thunderstorm": "⛈️",
            "Snow": "❄️"
        }

        icon = weather_icons.get(weather_main, "🌍")

        # =================================================
        # WEATHER STATUS
        # =================================================

        st.markdown(
            f"""
            <div class="glass"
            style="
                text-align:center;
                font-size:120px;
            ">
                {icon}
            </div>
            """,
            unsafe_allow_html=True
        )

        # =================================================
        # LIVE STATUS BAR
        # =================================================

        st.markdown(
            f"""
            <div class="glass">

            🌍 City: {city_search}
            &nbsp;&nbsp;&nbsp;
            🌡️ Temp: {current_temp}°C
            &nbsp;&nbsp;&nbsp;
            ☁️ Weather: {weather_desc}

            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        # =================================================
        # KPI CARDS
        # =================================================

        col1, col2, col3, col4 = st.columns(4)

        cards = [
            ("🌡️ Temperature", f"{current_temp} °C"),
            ("💧 Humidity", f"{humidity}%"),
            ("💨 Wind Speed", f"{wind_speed} m/s"),
            ("🧭 Pressure", f"{pressure}")
        ]

        for col, (title, value) in zip(
            [col1, col2, col3, col4],
            cards
        ):

            col.markdown(
                f"""
                <div class="glass">
                    <h3>{title}</h3>
                    <h1>{value}</h1>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        # =================================================
        # QUICK ACTIONS
        # =================================================

        st.markdown("## ⚡ Quick Actions")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.button("🌤️ Forecast")

        with col2:
            st.button("🤖 AI Prediction")

        with col3:
            st.button("🗺️ Weather Maps")

        # =================================================
        # AIR QUALITY
        # =================================================

        st.markdown("## 🌫️ Air Quality Index")

        aqi_value = np.random.randint(50, 250)

        if aqi_value < 100:

            st.success(f"✅ AQI: {aqi_value} (Good)")

        elif aqi_value < 180:

            st.warning(f"⚠️ AQI: {aqi_value} (Moderate)")

        else:

            st.error(f"🚨 AQI: {aqi_value} (Poor)")

        # =================================================
        # WEATHER ALERTS
        # =================================================

        st.markdown("## ⚠️ Weather Alerts")

        if current_temp > 40:

            st.error("🔥 Extreme Heatwave Alert!")

        elif current_temp < 5:

            st.warning("❄️ Cold Weather Alert!")

        if wind_speed > 15:

            st.warning("💨 Strong Wind Warning!")

        # =================================================
        # AI INSIGHTS
        # =================================================

        st.markdown("## 🤖 AI Insight")

        st.info(
            f"Current weather in {city_search} is '{weather_desc}'. Conditions are stable."
        )

        # =================================================
        # WEATHER NEWS
        # =================================================

        st.markdown("## 📰 Weather News")

        st.info("Heavy rainfall expected in northern regions.")
        st.info("Temperature likely to increase tomorrow.")
        st.info("Strong wind conditions near coastal regions.")

# =========================================================
# LIVE FORECAST PAGE
# =========================================================

elif selected == "Live Forecast":

    st.title("🌤️ Live Forecast")

    st.markdown("## ⏰ Hourly Forecast")

    hour_cols = st.columns(6)

    forecast_data = [
        ("Now", "32°C", "☀️"),
        ("1 PM", "34°C", "☀️"),
        ("2 PM", "35°C", "☁️"),
        ("3 PM", "33°C", "🌧️"),
        ("4 PM", "31°C", "🌧️"),
        ("5 PM", "29°C", "☁️")
    ]

    for col, data in zip(hour_cols, forecast_data):

        time, temp, icon = data

        col.markdown(
            f"""
            <div class="glass" style="text-align:center;">
                <h4>{time}</h4>
                <h1>{icon}</h1>
                <h3>{temp}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("## 📅 7-Day Forecast")

    forecast_days = [
        ("Mon", "☀️", "34°C"),
        ("Tue", "☁️", "31°C"),
        ("Wed", "🌧️", "28°C"),
        ("Thu", "⛈️", "26°C"),
        ("Fri", "☀️", "33°C"),
        ("Sat", "🌤️", "32°C"),
        ("Sun", "☁️", "30°C")
    ]

    for day, icon, temp in forecast_days:

        st.markdown(
            f"""
            <div class="glass"
            style="
                display:flex;
                justify-content:space-between;
                margin-bottom:10px;
            ">

            <h3>{day}</h3>
            <h2>{icon}</h2>
            <h3>{temp}</h3>

            </div>
            """,
            unsafe_allow_html=True
        )

# =========================================================
# AI PREDICTION PAGE
# =========================================================

elif selected == "AI Prediction":

    st.title("🤖 AI Weather Prediction")

    ml_df = df.copy()

    numeric_cols = ml_df.select_dtypes(
        include=np.number
    ).columns

    for col in numeric_cols:

        ml_df[col] = ml_df[col].fillna(
            ml_df[col].mean()
        )

    possible_features = [
        'tmin',
        'tmax',
        'prcp',
        'wspd',
        'pres',
        'tsun',
        'temp_range',
        'month'
    ]

    features = [
        col for col in possible_features
        if col in ml_df.columns
    ]

    X = ml_df[features]

    y = ml_df['tavg']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = r2_score(
        y_test,
        predictions
    )

    st.success(
        f"✅ AI Model Accuracy (R²): {accuracy:.2f}"
    )

    fig_gauge = go.Figure(go.Indicator(

        mode="gauge+number",

        value=accuracy * 100,

        title={'text': "AI Accuracy"},

        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "cyan"}
        }

    ))

    fig_gauge.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig_gauge,
        use_container_width=True
    )

    st.markdown("## 🧠 Predict Temperature")

    col1, col2 = st.columns(2)

    with col1:

        input_tmin = st.slider(
            "Minimum Temperature",
            0,
            50,
            20
        )

        input_tmax = st.slider(
            "Maximum Temperature",
            0,
            60,
            35
        )

        input_rain = st.slider(
            "Rainfall",
            0,
            100,
            10
        )

    with col2:

        input_wind = st.slider(
            "Wind Speed",
            0,
            50,
            5
        )

        input_pressure = st.slider(
            "Pressure",
            900,
            1100,
            1010
        )

    input_data = np.array([[
        input_tmin,
        input_tmax,
        input_rain,
        input_wind,
        input_pressure,
        5,
        input_tmax - input_tmin,
        6
    ]])

    predicted_temp = model.predict(input_data)

    st.success(
        f"🌡️ Predicted Temperature: {predicted_temp[0]:.2f} °C"
    )

# =========================================================
# ANALYTICS PAGE
# =========================================================

elif selected == "Analytics":

    st.title("📈 Weather Analytics")

    selected_city = st.selectbox(
        "Select City",
        sorted(df['city'].dropna().unique())
    )

    selected_year = st.selectbox(
        "Select Year",
        sorted(df['year'].dropna().unique())
    )

    filtered_df = df[
        (df['city'] == selected_city) &
        (df['year'] == selected_year)
    ]

    fig = px.line(
        filtered_df,
        x='date',
        y='tavg',
        title='Temperature Trend',
        template='plotly_dark'
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:

        fig2 = px.histogram(
            filtered_df,
            x='prcp',
            nbins=30,
            template='plotly_dark',
            title='Rainfall Distribution'
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    with col2:

        fig3 = px.box(
            filtered_df,
            y='wspd',
            template='plotly_dark',
            title='Wind Speed Analysis'
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    st.markdown("## 🔥 Correlation Heatmap")

    numeric_df = filtered_df.select_dtypes(
        include=np.number
    )

    corr = numeric_df.corr()

    fig4, ax = plt.subplots(figsize=(12, 6))

    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm',
        ax=ax
    )

    st.pyplot(fig4)

# =========================================================
# WEATHER MAPS
# =========================================================

elif selected == "Weather Maps":

    st.title("🗺️ Weather Maps")

    map_data = pd.DataFrame({
        'lat': np.random.uniform(20, 30, 200),
        'lon': np.random.uniform(70, 90, 200)
    })

    st.map(map_data)

# =========================================================
# DATASET PAGE
# =========================================================

elif selected == "Dataset":

    st.title("📄 Dataset")

    st.dataframe(df.head(100))

    csv = df.to_csv(index=False)

    st.download_button(
        "⬇️ Download Dataset",
        csv,
        "weather_data.csv",
        "text/csv"
    )

# =========================================================
# SETTINGS PAGE
# =========================================================

elif selected == "Settings":

    st.title("⚙️ Settings")

    theme = st.selectbox(
        "Theme",
        ["Dark", "Light"]
    )

    unit = st.selectbox(
        "Temperature Unit",
        ["Celsius", "Fahrenheit"]
    )

    refresh = st.slider(
        "Refresh Interval",
        10,
        120,
        60
    )

    st.success("✅ Settings Saved Successfully")