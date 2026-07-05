import streamlit as st
import pickle
import numpy as np
import pandas as pd

# ------------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------------
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------------
# LOAD MODELS
# ------------------------------------------------------
scaler = pickle.load(open("Models/scaler.pkl", "rb"))
kmeans = pickle.load(open("Models/kmeans.pkl", "rb"))
similarity_df = pickle.load(open("Models/similarity.pkl", "rb"))

# ------------------------------------------------------
# CSS
# ------------------------------------------------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"]{
    font-family: 'Poppins', sans-serif;
}

.stApp{
    background:#f5f7ff;
}

/* Sidebar */

section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#071437,#121f63,#2d1976);
    color:white;
}

section[data-testid="stSidebar"] *{
    color:white;
}

/* Hero */

.hero{

background:linear-gradient(
135deg,
#ffffff,
#eef2ff);

padding:35px;

border-radius:25px;

box-shadow:0px 10px 30px rgba(0,0,0,.08);

margin-bottom:25px;

}

.hero h1{

font-size:52px;

font-weight:800;

color:#111b4f;

margin-bottom:5px;

}

.hero p{

font-size:22px;

color:#666;

}

/* Cards */

.card{

background:white;

padding:25px;

border-radius:22px;

box-shadow:0 8px 30px rgba(0,0,0,.08);

margin-bottom:25px;

transition:.3s;

}

.card:hover{

transform:translateY(-6px);

box-shadow:0px 18px 40px rgba(0,0,0,.15);

}

.small-card{

background:linear-gradient(135deg,#ffffff,#eef8ff);

padding:22px;

border-radius:20px;

box-shadow:0 6px 18px rgba(0,0,0,.07);

text-align:center;

height:150px;

}

/* Buttons */

.stButton>button{

width:100%;

height:52px;

font-size:18px;

font-weight:700;

color:white;

border:none;

border-radius:15px;

background:linear-gradient(90deg,#3b82f6,#b832e9);

transition:.3s;

}

.stButton>button:hover{

background:linear-gradient(90deg,#2563eb,#9333ea);

transform:scale(1.02);

}

/* Inputs */

input{

border-radius:12px !important;

}

div[data-baseweb="select"]{

border-radius:12px;

}



</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------
with st.sidebar:

    st.markdown(
        """
        <center>

        <h1 style="font-size:38px;">
        🛒<br>
        Shopper<br>
        <span style="color:#8b5cf6;">Spectrum</span>

        </h1>

        </center>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Navigation")

    page = st.radio(
        "",
        [
            "🏠 Home",
            "👥 Customer Segmentation",
            "🛍 Product Recommendation"
        ]
    )
    st.markdown("""
    <div style="background:rgba(255,255,255,0.08);
                padding:20px;
                border-radius:18px;
                margin-top:20px;">
        <h3>⭐ Smart Insights</h3>
        <p>Use data to understand customers and recommend the best products.</p>
    </div>
    """, unsafe_allow_html=True)
  

# ------------------------------------------------------
# HERO
# ------------------------------------------------------

st.markdown("""

<div class="hero">

<h1>🛒 Shopper Spectrum</h1>

<p>

Customer Segmentation & Product Recommendation System

</p>

</div>

""", unsafe_allow_html=True)
# ==========================================================
# HOME PAGE
# ==========================================================
if page == "🏠 Home":

    # -------------------------------
    # About Project
    # -------------------------------

    st.markdown("""
    <div class="card">

    <h2>📘 About This Project</h2>

    <p style="font-size:17px;line-height:1.8;">

    <b>Shopper Spectrum</b> is a Machine Learning application that helps
    businesses understand customer purchasing behaviour using
    <b>RFM Analysis</b> and <b>KMeans Clustering</b>.

    The application also recommends products using
    <b>Item-Based Collaborative Filtering</b> so businesses can improve
    customer engagement and increase sales.

    </p>

    </div>
    """, unsafe_allow_html=True)

    # -------------------------------
    # Feature Cards
    # -------------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="small-card">

        <h2>👥 Customer Segmentation</h2>

        <p style="font-size:17px;">

        Group customers using
        <br><br>

        <b>KMeans Clustering</b>

        </p>

        </div>

        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="small-card">

        <h2>🛍 Product Recommendation</h2>

        <p style="font-size:17px;">

        Recommend products using
        <br><br>

        <b>Collaborative Filtering</b>

        </p>

        </div>

        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Three Main Cards
    # -------------------------------

    left, middle, right = st.columns([1, 1.2, 1])

    # ======================================
    # LEFT CARD
    # ======================================

    with left:

        st.markdown("""
        <div class="card">

        <h2 style="color:#6D28D9;">
        📄 Project Description
        </h2>

        <hr>

        <ul style="font-size:17px;line-height:2;">

        <li>Customer Segmentation using KMeans</li>

        <li>RFM Customer Analysis</li>

        <li>Product Recommendation System</li>

        <li>Item-Based Collaborative Filtering</li>

        <li>Retail Customer Analytics</li>

        <li>Business Decision Support</li>

        </ul>

        <br>

        <h3>📂 Dataset</h3>

        <p>

        Online Retail Dataset containing customer
        transactions, invoice details,
        products, quantities and prices.

        </p>

        </div>
        """, unsafe_allow_html=True)

    # ======================================
    # MIDDLE CARD
    # ======================================

    with middle:

        st.markdown("""
        <div class="card">

        <h2 style="color:#2563EB;">
        👥 Customer Segmentation
        </h2>

        <p>

        Enter the customer's RFM values
        to identify the customer segment.

        </p>

        </div>
        """, unsafe_allow_html=True)

        st.info("Go to **Customer Segmentation** from the sidebar to predict customer groups.")

    # ======================================
    # RIGHT CARD
    # ======================================

    with right:

        st.markdown("""
        <div class="card">

        <h2 style="color:#EC4899;">
        🛒 Product Recommendation
        </h2>

        <p>

        Recommend similar products
        using Item-Based Collaborative Filtering.

        </p>

        </div>

        """, unsafe_allow_html=True)

        st.success("Open **Product Recommendation** from the sidebar to explore similar products.")

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------------
    # Footer Statistics
    # -------------------------------

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("📦 Products", len(similarity_df.index))

    with c2:
        st.metric("🤖 ML Models", "2")

    with c3:
        st.metric("🎯 Recommendation", "Top 5")

    with c4:
        st.metric("📊 Analysis", "RFM")
        # ==========================================================
# CUSTOMER SEGMENTATION PAGE
# ==========================================================

elif page == "👥 Customer Segmentation":

    st.markdown("""
    <div class="card">

    <h2 style="color:#2563EB;">
    👥 Customer Segmentation
    </h2>

    <p style="font-size:17px;">

    Predict the customer segment using
    <b>Recency</b>, <b>Frequency</b> and
    <b>Monetary (RFM)</b> values.

    </p>

    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1,1])

    # ---------------------------------------------------
    # LEFT COLUMN
    # ---------------------------------------------------

    with left:

        st.markdown("""
        <div class="card">
        <h3>📝 Customer Details</h3>
        </div>
        """, unsafe_allow_html=True)

        recency = st.number_input(
            "📅 Recency (Days)",
            min_value=0,
            max_value=365,
            value=30,
            step=1
        )

        frequency = st.number_input(
            "🛒 Frequency",
            min_value=1,
            max_value=500,
            value=5,
            step=1
        )

        monetary = st.number_input(
            "💰 Monetary Value",
            min_value=0.0,
            value=1000.0,
            step=100.0
        )

        predict = st.button("🚀 Predict Customer Segment")

    # ---------------------------------------------------
    # RIGHT COLUMN
    # ---------------------------------------------------

    with right:

        st.markdown("""
        <div class="card">

        <h3>📖 Segment Information</h3>

        <hr>

        💎 <b>High Value Customer</b>

        <br>
        Premium customers with high spending.

        <br><br>

        🛍 <b>Regular Customer</b>

        <br>
        Frequent buyers contributing stable revenue.

        <br><br>

        🌱 <b>New Customer</b>

        <br>
        Recently acquired customers.

        <br><br>

        ⚠ <b>At Risk Customer</b>

        <br>
        Customers who haven't purchased recently.

        </div>

        """, unsafe_allow_html=True)

    # ---------------------------------------------------
    # PREDICTION
    # ---------------------------------------------------

    if predict:

        X = np.array([[recency, frequency, monetary]])

        X_scaled = scaler.transform(X)

        cluster = kmeans.predict(X_scaled)[0]

        segment_names = {

            0: "💎 High Value Customer",

            1: "🛍 Regular Customer",

            2: "🌱 New Customer",

            3: "⚠️ At Risk Customer"

        }

        segment = segment_names.get(cluster, "Unknown")

        st.markdown("<br>", unsafe_allow_html=True)

        st.success(f"### Predicted Segment : {segment}")

        # --------------------------------------
        # Description Card
        # --------------------------------------

        if cluster == 0:

            st.markdown("""

            <div class="card">

            <h2>💎 High Value Customer</h2>

            <p style="font-size:17px;">

            ✔ Loyal Customer

            <br>

            ✔ Highest Revenue

            <br>

            ✔ Frequent Purchases

            <br>

            ✔ Excellent Retention Rate

            </p>

            </div>

            """, unsafe_allow_html=True)

        elif cluster == 1:

            st.markdown("""

            <div class="card">

            <h2>🛍 Regular Customer</h2>

            <p style="font-size:17px;">

            ✔ Purchases Frequently

            <br>

            ✔ Moderate Spending

            <br>

            ✔ Consistent Shopping Behaviour

            </p>

            </div>

            """, unsafe_allow_html=True)

        elif cluster == 2:

            st.markdown("""

            <div class="card">

            <h2>🌱 New Customer</h2>

            <p style="font-size:17px;">

            ✔ Recently Joined

            <br>

            ✔ Opportunity for Engagement

            <br>

            ✔ Potential Future Loyal Customer

            </p>

            </div>

            """, unsafe_allow_html=True)

        else:

            st.markdown("""

            <div class="card">

            <h2>⚠ At Risk Customer</h2>

            <p style="font-size:17px;">

            ✔ Long Time Since Last Purchase

            <br>

            ✔ Requires Promotional Offers

            <br>

            ✔ Retention Campaign Recommended

            </p>

            </div>

            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("---")

    m1, m2, m3 = st.columns(3)

    with m1:
        st.metric("📅 Recency", recency)

    with m2:
        st.metric("🛒 Frequency", frequency)

    with m3:
        st.metric("💰 Monetary", f"₹ {monetary:,.2f}")
        # ==========================================================
# PRODUCT RECOMMENDATION PAGE
# ==========================================================

elif page == "🛍 Product Recommendation":

    st.markdown("""
    <div class="card">

    <h2 style="color:#EC4899;">
    🛒 Product Recommendation
    </h2>

    <p style="font-size:17px;">
    Select a product to discover similar products using
    <b>Item-Based Collaborative Filtering.</b>
    </p>

    </div>
    """, unsafe_allow_html=True)

    left, right = st.columns([1,1])

    # --------------------------------------------
    # LEFT PANEL
    # --------------------------------------------

    with left:

        st.markdown("""
        <div class="card">
        <h3>🔍 Choose a Product</h3>
        </div>
        """, unsafe_allow_html=True)

        product_list = sorted(similarity_df.index.tolist())

        selected_product = st.selectbox(
            "Product",
            product_list
        )

        recommend = st.button("✨ Recommend Products")

    # --------------------------------------------
    # RIGHT PANEL
    # --------------------------------------------

    with right:

        st.markdown("""
        <div class="card">

        <h3>ℹ Recommendation Engine</h3>

        <hr>

        This recommendation system uses

        <br><br>

        ✔ Item-Based Collaborative Filtering

        <br>

        ✔ Product Similarity Matrix

        <br>

        ✔ Customer Purchase Behaviour

        <br>

        ✔ Cosine Similarity

        <br>

        ✔ Top 5 Product Recommendation

        </div>
        """, unsafe_allow_html=True)

    # --------------------------------------------
    # RECOMMENDATION
    # --------------------------------------------

    if recommend:

        similar_products = similarity_df[selected_product]\
            .sort_values(ascending=False)[1:6]

        st.markdown("<br>", unsafe_allow_html=True)

        st.success(
            f"Top Recommendations for **{selected_product}**"
        )

        c1, c2 = st.columns(2)

        recommendations = list(similar_products.index)

        for i, product in enumerate(recommendations):

            card = f"""
            <div class="card">

            <h3>🛍 Product {i+1}</h3>

            <hr>

            <p style="font-size:18px;">
            <b>{product}</b>
            </p>

            <br>

            <span style="
            background:#EEF2FF;
            color:#4F46E5;
            padding:8px 16px;
            border-radius:20px;
            font-weight:600;
            ">
            Recommended
            </span>

            </div>
            """

            if i % 2 == 0:
                with c1:
                    st.markdown(card, unsafe_allow_html=True)
            else:
                with c2:
                    st.markdown(card, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.subheader("📊 Similarity Scores")

        score_df = pd.DataFrame({
            "Recommended Product": similar_products.index,
            "Similarity Score":
            np.round(similar_products.values,3)
        })

        st.dataframe(
            score_df,
            use_container_width=True,
            hide_index=True
        )

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<hr>

<div style="text-align:center; padding:20px;">

<h3 style="color:#4F46E5;">
🛒 Shopper Spectrum
</h3>

<p style="font-size:16px; color:gray;">

Customer Segmentation & Product Recommendation System

</p>

<p style="color:#888;">

Developed using ❤️ Streamlit | Machine Learning | Python

</p>

</div>

""", unsafe_allow_html=True)