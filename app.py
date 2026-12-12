import streamlit as st

st.set_page_config(page_title="Smart Student Planner", page_icon="📚", layout="centered")

st.title("📚 Smart Student Planner")
st.write("Plan your study time before exams. Adjust the inputs below to see your available hours.")

# Inputs
num_subjects = st.slider("Number of subjects", min_value=1, max_value=15, value=5)
daily_hours = st.slider("Daily study hours", min_value=1, max_value=12, value=4)
days_left = st.slider("Days until exams", min_value=1, max_value=180, value=30)

total_hours = daily_hours * days_left
hours_per_subject = total_hours / num_subjects

st.subheader("Your Study Plan")

col1, col2, col3 = st.columns(3)
col1.metric("Total study hours", f"{total_hours} hrs")
col2.metric("Hours per subject", f"{hours_per_subject:.1f} hrs")
col3.metric("Days remaining", f"{days_left}")

st.progress(min(days_left / 180, 1.0), text="Exam countdown (relative to 180 days)")

st.subheader("Study hours by subject")
st.caption("This is an equal-time estimate. You can change the hours allocated to each subject.")

for subject_num in range(1, num_subjects + 1):
    allocated = st.slider(
        f"Subject {subject_num}",
        min_value=0.0,
        max_value=float(total_hours),
        value=float(hours_per_subject),
        step=0.5,
        key=f"subject_{subject_num}",
    )
    st.write(f"Planned: **{allocated:.1f} hours**")

st.info(
    "Tip: Give more time to difficult subjects and less to topics you already understand. "
    "The subject sliders are individual allocations and may add up to more or less than your total."
)
