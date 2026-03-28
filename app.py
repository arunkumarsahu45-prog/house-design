import streamlit as st
from planner import generate_advanced_floor
from ai_generator import generate_rooms
import plotly.graph_objects as go
from utils import get_furniture, estimate_cost, validate_rooms

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI House Planner", layout="wide")

st.title("🏡 AI Smart House Planner")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Configuration")

mode = st.sidebar.radio("Mode", ["Manual", "AI"])

width = st.sidebar.slider("Width", 10, 50, 20)
height = st.sidebar.slider("Height", 10, 50, 20)

# ---------------- ROOM SELECTION ----------------
rooms = []

if mode == "Manual":
    rooms = st.sidebar.multiselect(
        "Select Rooms",
        ["Hall", "Kitchen", "Bedroom", "Bathroom", "Dining", "Office"],
        default=["Hall", "Kitchen", "Bedroom"]
    )

else:
    prompt = st.sidebar.text_input("Describe your house", "modern 2BHK")

    if st.sidebar.button("Generate Rooms AI"):
        rooms = generate_rooms(prompt)

        # Show generated rooms
        st.sidebar.write("🤖 AI Suggested Rooms:")
        st.sidebar.write(rooms)

# ---------------- GENERATE BUTTON ----------------
generate_clicked = st.sidebar.button("🚀 Generate Plan")

# ---------------- MAIN LOGIC ----------------
if generate_clicked:

    # Validate rooms
    valid, msg = validate_rooms(rooms)
    if not valid:
        st.error(msg)
        st.stop()

    # ---------------- 2D FLOOR PLAN ----------------
    st.subheader("📐 Smart 2D Layout")
    fig, layout = generate_advanced_floor(width, height, rooms)
    st.pyplot(fig)

    # ---------------- COST ESTIMATION ----------------
    cost = estimate_cost(width, height)
    st.subheader("💰 Estimated Cost")
    st.write(f"₹ {cost:,}")

    # ---------------- 3D VISUALIZATION ----------------
    st.subheader("🧊 3D Interactive House")

    fig3d = go.Figure()

    for room, x, y, w, h in layout:
        fig3d.add_trace(go.Mesh3d(
            x=[x, x+w, x+w, x, x, x+w, x+w, x],
            y=[y, y, y+h, y+h, y, y, y+h, y+h],
            z=[0, 0, 0, 0, 3, 3, 3, 3],
            opacity=0.5,
            name=room
        ))

    fig3d.update_layout(
        scene=dict(
            xaxis_title='Width',
            yaxis_title='Depth',
            zaxis_title='Height'
        ),
        height=600
    )

    st.plotly_chart(fig3d)

    # ---------------- FURNITURE ----------------
    st.subheader("🛋️ Furniture Suggestions")

    for room in rooms:
        furniture = get_furniture(room)
        st.write(f"**{room}:** {', '.join(furniture)}")

    st.success("✅ Advanced Plan Generated Successfully!")