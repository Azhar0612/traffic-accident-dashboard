from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

print("⚡ Loading optimized dataset...")

cols = [
    'Severity',
    'Start_Time',
    'State',
    'Weather_Condition',
    'Visibility(mi)',
    'Temperature(F)',
    'Start_Lat',
    'Start_Lng'
]

df = pd.read_csv("data/accidents.csv", usecols=cols, nrows=300000)

df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df['Hour'] = df['Start_Time'].dt.hour
df['Day'] = df['Start_Time'].dt.day_name()

print("✅ Data Ready")

@app.route('/')
def home():
    state_filter = request.args.get('state')
    day_filter = request.args.get('day')

    filtered_df = df.copy()

    if state_filter:
        filtered_df = filtered_df[filtered_df['State'] == state_filter]

    if day_filter:
        filtered_df = filtered_df[filtered_df['Day'] == day_filter]

    return render_template(
        "index.html",
        states=sorted(df['State'].dropna().unique()),
        days=sorted(df['Day'].dropna().unique()),
        total=len(filtered_df),
        severity=round(filtered_df['Severity'].mean(), 2),
        top_state=filtered_df['State'].value_counts().idxmax(),

        hour_data=filtered_df['Hour'].value_counts().sort_index().to_dict(),
        weather_data=filtered_df['Weather_Condition'].value_counts().head(10).to_dict(),
        state_data=filtered_df['State'].value_counts().head(10).to_dict(),
        day_data=filtered_df['Day'].value_counts().to_dict(),

        temp_data=filtered_df['Temperature(F)'].dropna().head(500).tolist(),
        visibility_data=filtered_df['Visibility(mi)'].dropna().head(500).tolist(),

        lat=filtered_df['Start_Lat'].dropna().head(1000).tolist(),
        lng=filtered_df['Start_Lng'].dropna().head(1000).tolist()
    )

if __name__ == "__main__":
    app.run(debug=False)

    import webbrowser

if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=False)