import streamlit as st

st.title("🏋️ Fitness Workout Planner")

st.header("Build Your Workout")

# Widgets
name = st.text_input("Enter your name")

workout_type = st.selectbox(
    "Choose a workout type",
    ["Cardio", "Strength Training", "Yoga"]
)

duration = st.slider(
    "Workout Duration (minutes)",
    min_value=10,
    max_value=120,
    value=30
)

weight = st.number_input(
    "Enter your weight (lbs)",
    min_value=50,
    max_value=500,
    value=150
)

extras = st.multiselect(
    "Select optional activities",
    ["Stretching", "Warm-up", "Cool-down", "Core Work"]
)

intensity = st.radio(
    "Workout Intensity",
    ["Low", "Moderate", "High"]
)

water_breaks = st.checkbox("Include water breaks")

notes = st.text_area("Workout Notes")

workout_date = st.date_input("Workout Date")

st.subheader("Workout Summary")

# Calories burned calculation
if workout_type == "Cardio":
    calories_per_min = 10
elif workout_type == "Strength Training":
    calories_per_min = 8
else:
    calories_per_min = 5

# Intensity adjustment
if intensity == "Moderate":
    calories_per_min *= 1.2
elif intensity == "High":
    calories_per_min *= 1.5

estimated_calories = int(calories_per_min * duration)

# Personalized message
if name:
    st.write(f"Welcome, **{name}**!")
else:
    st.warning("Please enter your name for a personalized plan.")

st.write(f"📅 Workout Date: {workout_date}")
st.write(f"🏃 Workout Type: {workout_type}")
st.write(f"⏱ Duration: {duration} minutes")
st.write(f"⚡ Intensity: {intensity}")

# Conditional content
if workout_type == "Cardio":
    st.info("Cardio improves heart health and endurance.")
elif workout_type == "Strength Training":
    st.info("Strength training helps build muscle and increase metabolism.")
else:
    st.info("Yoga improves flexibility, balance, and mindfulness.")

if water_breaks:
    st.success("Remember to stay hydrated during your workout!")

if extras:
    st.write("Selected extras:")
    for item in extras:
        st.write(f"• {item}")

# Metrics
st.metric("Estimated Calories Burned", estimated_calories)

# Progress indicator
goal_minutes = 60
progress_value = min(duration / goal_minutes, 1.0)
st.progress(progress_value)

if duration >= goal_minutes:
    st.success("🎉 You've reached the recommended 60-minute workout goal!")
else:
    st.warning(
        f"You are {goal_minutes - duration} minutes away from the 60-minute goal."
    )

if notes:
    st.write("📝 Notes:")
    st.write(notes)

# Example code display
st.code(
    f"""
Workout Type: {workout_type}
Duration: {duration} minutes
Estimated Calories Burned: {estimated_calories}
""",
    language="python"
)