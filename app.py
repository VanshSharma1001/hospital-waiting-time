import streamlit as st
import pandas as pd
import numpy as np

# ------------------------------------------
# Simulated hospital dataset (local)
# ------------------------------------------
def create_hospital_data():
    data = {
        "Region": ["New York", "New York", "New York", "California", "California", "Texas", "Texas", "Florida", "Florida"],
        "Hospital Name": [
            "New York General", "Liberty Health Center", "Downtown Medical",
            "California Care", "Golden State Hospital",
            "Texas Health Institute", "Austin Central Hospital",
            "Miami Life Care", "Sunshine Medical"
        ],
        "Department": [
            "Cardiology", "Orthopedics", "Pediatrics",
            "Cardiology", "Oncology",
            "Orthopedics", "Neurology",
            "Cardiology", "General"
        ],
        # Random waiting times in minutes
        "Average Waiting Time (mins)": np.random.randint(15, 180, 9),
        "Beds Available": np.random.randint(5, 50, 9)
    }
    return pd.DataFrame(data)

# Create local hospital dataset
hospital_df = create_hospital_data()

# ------------------------------------------
# Streamlit App UI
# ------------------------------------------
st.set_page_config(page_title="Hospital Finder", page_icon="🏥", layout="wide")
st.title("🏥 Hospital Finder Application")

st.write("Search for hospitals in your region and find the one with the **shortest waiting time**.")

# ------------------------------------------
# Search Input
# ------------------------------------------
region_input = st.text_input("Enter your region (e.g., New York, Texas, California, Florida):")

# Optional: filter by department
departments = ["All"] + sorted(hospital_df["Department"].unique().tolist())
department_filter = st.selectbox("Select Department (optional):", departments)

# ------------------------------------------
# Search Logic
# ------------------------------------------
if region_input.strip() != "":
    region_filtered = hospital_df[hospital_df["Region"].str.lower() == region_input.lower()]

    if department_filter != "All":
        region_filtered = region_filtered[region_filtered["Department"] == department_filter]

    if region_filtered.empty:
        st.warning("⚠️ No hospitals found in that region.")
    else:
        # Sort by waiting time (ascending)
        region_sorted = region_filtered.sort_values(by="Average Waiting Time (mins)", ascending=True)

        st.subheader(f"🏙️ Hospitals in {region_input.title()}")
        st.dataframe(region_sorted, use_container_width=True)

        # Show best option
        best_hospital = region_sorted.iloc[0]
        st.success(
            f"✅ **Recommended Hospital:** {best_hospital['Hospital Name']}  "
            f"({best_hospital['Department']}) — Average Waiting Time: "
            f"**{best_hospital['Average Waiting Time (mins)']} mins**"
        )

        # Plot visualization
        st.bar_chart(
            data=region_sorted.set_index("Hospital Name")["Average Waiting Time (mins)"],
            use_container_width=True
        )
else:
    st.info("🔍 Please enter a region to begin your search.")

# ------------------------------------------
# Data Export (Optional)
# ------------------------------------------
st.download_button(
    label="📥 Download Hospital Data (CSV)",
    data=hospital_df.to_csv(index=False).encode('utf-8'),
    file_name="hospital_data.csv",
    mime="text/csv"
)

st.caption("Built with ❤️ using Streamlit, Pandas, and NumPy.")
