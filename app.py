import streamlit as st
import random
import time

# Set page config
st.set_page_config(
    page_title="Umbrella Store",
    page_icon="☂️",
    layout="wide"
)

# Add anime-style background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    background-image:
        radial-gradient(circle at 20% 80%, rgba(120, 119, 198, 0.3) 0%, transparent 50%),
        radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3) 0%, transparent 50%),
        radial-gradient(circle at 40% 40%, rgba(120, 219, 255, 0.3) 0%, transparent 50%);
    background-size: cover;
    background-attachment: fixed;
}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 1
if 'selected_umbrella' not in st.session_state:
    st.session_state.selected_umbrella = None
if 'weather' not in st.session_state:
    st.session_state.weather = random.choice(['Rainy', 'Sunny', 'Overcast'])
if 'discount_type' not in st.session_state:
    st.session_state.discount_type = None

def calculate_price(base_price, weather, discount_type):
    """Calculate final price with weather surcharge and discount"""
    # Weather surcharge
    if weather == 'Rainy':
        surcharge = base_price * 0.5  # +50%
    elif weather == 'Sunny':
        surcharge = base_price * 0.25  # +25%
    else:  # Overcast
        surcharge = 0

    # Discount
    discount = 0
    if discount_type == 'Senior Citizen':
        discount = 5
    elif discount_type == 'Student':
        discount = 2
    elif discount_type == 'Otaku':
        discount = 10

    final_price = base_price + surcharge - discount
    return final_price, surcharge, discount

def page1_umbrella_selection():
    """Page 1: Umbrella selection menu"""
    st.title("☂️ Umbrella Store")
    st.subheader("Welcome to our Umbrella Vending Machine!")

    # Weather indicator
    weather_emoji = {"Rainy": "🌧️", "Sunny": "☀️", "Overcast": "☁️"}
    st.info(f"**Current Weather:** {weather_emoji[st.session_state.weather]} {st.session_state.weather}")

    st.subheader("Select your umbrella:")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style="width: 200px; height: 200px; overflow: hidden; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-bottom: 15px;">
            <img src="https://www.umbrellaworkshop.com/wp-content/uploads/2024/10/Hero-image-1-1.jpg" style="width: 100%; height: 100%; object-fit: cover;" alt="Normal Umbrella">
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <style>
        div[data-testid="stButton"] button {
            width: 200px !important;
            height: 60px !important;
            border-radius: 10px !important;
            font-size: 14px !important;
            font-weight: bold !important;
        }
        </style>
        """, unsafe_allow_html=True)
        if st.button("Normal Umbrella\n$15", key="normal"):
            st.session_state.selected_umbrella = {
                'name': 'Normal Umbrella',
                'price': 15,
                'image': 'https://www.umbrellaworkshop.com/wp-content/uploads/2024/10/Hero-image-1-1.jpg'
            }
            st.session_state.current_page = 2
            st.rerun()

    with col2:
        st.markdown("""
        <div style="width: 200px; height: 200px; overflow: hidden; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-bottom: 15px;">
            <img src="https://64.media.tumblr.com/bbb5d5f8442238e1e7c617f8efdf21b0/tumblr_inline_omdd1vpu7U1r9eso7_540.jpg" style="width: 100%; height: 100%; object-fit: cover;" alt="Love Umbrella">
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <style>
        div[data-testid="stButton"] button {
            width: 200px !important;
            height: 60px !important;
            border-radius: 10px !important;
            font-size: 14px !important;
            font-weight: bold !important;
        }
        </style>
        """, unsafe_allow_html=True)
        if st.button("Love Umbrella\n$20", key="love"):
            st.session_state.selected_umbrella = {
                'name': 'Love Umbrella',
                'price': 20,
                'image': 'https://64.media.tumblr.com/bbb5d5f8442238e1e7c617f8efdf21b0/tumblr_inline_omdd1vpu7U1r9eso7_540.jpg'
            }
            st.session_state.current_page = 2
            st.rerun()

    with col3:
        st.markdown("""
        <div style="width: 200px; height: 200px; overflow: hidden; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-bottom: 15px;">
            <img src="https://i.pinimg.com/originals/87/47/60/87476077c787d0ef091eff3e948271ca.jpg" style="width: 100%; height: 100%; object-fit: cover;" alt="Totoro Umbrella">
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <style>
        div[data-testid="stButton"] button {
            width: 200px !important;
            height: 60px !important;
            border-radius: 10px !important;
            font-size: 14px !important;
            font-weight: bold !important;
        }
        </style>
        """, unsafe_allow_html=True)
        if st.button("Totoro Umbrella\n$50", key="totoro"):
            st.session_state.selected_umbrella = {
                'name': 'Totoro Umbrella',
                'price': 50,
                'image': 'https://i.pinimg.com/originals/87/47/60/87476077c787d0ef091eff3e948271ca.jpg'
            }
            st.session_state.current_page = 2
            st.rerun()

def page2_payment_preview():
    """Page 2: Payment preview"""
    st.title("☂️ Payment Preview")

    if st.session_state.selected_umbrella is None:
        st.error("No umbrella selected!")
        if st.button("← Back to Selection"):
            st.session_state.current_page = 1
            st.rerun()
        return

    umbrella = st.session_state.selected_umbrella

    # Display selected umbrella
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(f"""
        <div style="width: 200px; height: 200px; overflow: hidden; border-radius: 10px; display: flex; align-items: center; justify-content: center;">
            <img src="{umbrella['image']}" style="width: 100%; height: 100%; object-fit: cover;" alt="{umbrella['name']}">
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.subheader(f"Selected: {umbrella['name']}")
        st.write(f"Base Price: ${umbrella['price']}")

    st.subheader("Discount Options (Optional)")
    discount_options = ["None", "Senior Citizen (-$5)", "Student (-$2)", "Otaku (-$10)"]

    discount_choice = st.selectbox(
        "Select your discount type:",
        discount_options,
        index=0
    )

    # Calculate prices
    discount_type = None
    if discount_choice != "None":
        # Extract discount type name (everything before " (-")
        discount_type = discount_choice.split(" (-")[0]

    final_price, surcharge, discount = calculate_price(
        umbrella['price'],
        st.session_state.weather,
        discount_type
    )

    # Display price breakdown
    st.subheader("Price Breakdown:")
    col1, col2 = st.columns(2)

    with col1:
        st.write(f"Base Price: ${umbrella['price']:.2f}")
        st.write(f"Weather Surcharge ({st.session_state.weather}): ${surcharge:.2f}")
        if discount > 0:
            st.write(f"Discount ({discount_type}): -${discount:.2f}")

    with col2:
        st.success(f"**Final Price: ${final_price:.2f}**")

    # Buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to Selection"):
            st.session_state.current_page = 1
            st.rerun()

    with col2:
        if st.button("💳 Pay Now", type="primary"):
            st.session_state.discount_type = discount_type
            st.session_state.current_page = 3
            st.rerun()

def page3_payment_success():
    """Page 3: Payment success"""
    st.title("✅ Payment Successful!")
    st.success("Thank you for your purchase!")

    umbrella = st.session_state.selected_umbrella
    final_price, surcharge, discount = calculate_price(
        umbrella['price'],
        st.session_state.weather,
        st.session_state.discount_type
    )

    st.write(f"**Item:** {umbrella['name']}")
    st.write(f"**Weather:** {st.session_state.weather}")
    if st.session_state.discount_type:
        st.write(f"**Discount Applied:** {st.session_state.discount_type}")
    st.write(f"**Total Paid:** ${final_price:.2f}")

    st.write("🎉 Your umbrella is ready for pickup!")
    st.write("Redirecting to home page in 5 seconds...")

    # Countdown timer
    progress_bar = st.progress(0)
    for i in range(100):
        time.sleep(0.05)
        progress_bar.progress(i + 1)

    # Reset and redirect
    st.session_state.current_page = 1
    st.session_state.selected_umbrella = None
    st.session_state.discount_type = None
    st.session_state.weather = random.choice(['Rainy', 'Sunny', 'Overcast'])
    st.rerun()

# Main app logic
if st.session_state.current_page == 1:
    page1_umbrella_selection()
elif st.session_state.current_page == 2:
    page2_payment_preview()
elif st.session_state.current_page == 3:
    page3_payment_success()