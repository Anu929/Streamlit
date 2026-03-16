import streamlit as st
st.title("🌊 Ocean Awareness App")
st.header("About the Ocean")
st.text("The ocean covers more than 70% of the Earth's surface.")
st.write("Oceans are home to millions of marine species and play an important role in climate regulation.")
st.markdown("### Importance of Oceans")
st.markdown("""
- Provides oxygen
- Supports marine biodiversity
- Regulates climate
- Source of food
""")
st.markdown("### Protect Marine Life")
if st.button("Show Message"):
    st.write("🌍 Save Oceans, Save Marine Life!")