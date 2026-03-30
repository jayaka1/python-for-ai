
import requests
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- Date Ranges ---
start_date_1 = "2026-03-01"
end_date_1   = "2026-03-10"

start_date_2 = "2026-03-11"
end_date_2   = "2026-03-20"

# --- Fetch Data Function ---
def fetch_weather(start_date, end_date):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude=21.17&longitude=72.83"
        f"&start_date={start_date}&end_date={end_date}"
        f"&daily=temperature_2m_max,temperature_2m_min"
    )
    response = requests.get(url)
    data = response.json()
    daily_data = data['daily']

    df = pd.DataFrame({
        'date': daily_data['time'],
        'max_temp': daily_data['temperature_2m_max'],
        'min_temp': daily_data['temperature_2m_min']
    })
    df['date'] = pd.to_datetime(df['date'])
    return df

# --- Fetch Both Ranges ---
df1 = fetch_weather(start_date_1, end_date_1)
df2 = fetch_weather(start_date_2, end_date_2)

print("Period 1 (Mar 1–10):")
print(df1)
print("\nPeriod 2 (Mar 11–20):")
print(df2)

#-----------------------------------------------------------#

# --- Comparison Plot ---
fig, axes = plt.subplots(1, 2, figsize=(16, 6), sharey=True)

# Plot Period 1
axes[0].plot(df1['date'], df1['max_temp'], marker='o', color='tomato',    label='Max Temp')
axes[0].plot(df1['date'], df1['min_temp'], marker='o', color='steelblue', label='Min Temp')
axes[0].fill_between(df1['date'], df1['min_temp'], df1['max_temp'], alpha=0.15, color='orange')
axes[0].set_title('Surat Weather: Mar 1–10, 2026')
axes[0].set_xlabel('Date')
axes[0].set_ylabel('Temperature (°C)')
axes[0].legend()
axes[0].tick_params(axis='x', rotation=30)

# Plot Period 2
axes[1].plot(df2['date'], df2['max_temp'], marker='o', color='tomato',    label='Max Temp')
axes[1].plot(df2['date'], df2['min_temp'], marker='o', color='steelblue', label='Min Temp')
axes[1].fill_between(df2['date'], df2['min_temp'], df2['max_temp'], alpha=0.15, color='orange')
axes[1].set_title('Surat Weather: Mar 11–20, 2026')
axes[1].set_xlabel('Date')
axes[1].legend()
axes[1].tick_params(axis='x', rotation=30)

plt.suptitle('Surat Temperature Comparison — March 2026', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('surat_weather_comparison.png')
plt.show()

#-----------------------------------------------------------#

# --- Overlay Comparison Plot (both periods on one chart) ---
# Reset index to compare day-by-day (Day 1 to Day 10)
df1_reset = df1.reset_index(drop=True)
df2_reset = df2.reset_index(drop=True)
days = [f"Day {i+1}" for i in range(10)]

plt.figure(figsize=(12, 6))
plt.plot(days, df1_reset['max_temp'], marker='o', color='tomato',     linestyle='-',  label='Max Temp (Mar 1–10)')
plt.plot(days, df1_reset['min_temp'], marker='o', color='steelblue',  linestyle='-',  label='Min Temp (Mar 1–10)')
plt.plot(days, df2_reset['max_temp'], marker='s', color='orangered',  linestyle='--', label='Max Temp (Mar 11–20)')
plt.plot(days, df2_reset['min_temp'], marker='s', color='dodgerblue', linestyle='--', label='Min Temp (Mar 11–20)')

plt.xlabel('Day')
plt.ylabel('Temperature (°C)')
plt.title('Surat Weather Overlay — Mar 1–10 vs Mar 11–20, 2026')
plt.legend()
plt.tight_layout()
plt.savefig('surat_weather_overlay.png')
plt.show()

#-----------------------------------------------------------#

# --- Summary Statistics Comparison ---
print("\n--- Summary Statistics ---")
for label, df in [("Mar 1–10", df1), ("Mar 11–20", df2)]:
    print(f"\n{label}:")
    print(f"  Avg Max Temp : {df['max_temp'].mean():.1f}°C")
    print(f"  Avg Min Temp : {df['min_temp'].mean():.1f}°C")
    print(f"  Highest Temp : {df['max_temp'].max():.1f}°C on {df.loc[df['max_temp'].idxmax(), 'date'].strftime('%b %d')}")
    print(f"  Lowest Temp  : {df['min_temp'].min():.1f}°C on {df.loc[df['min_temp'].idxmin(), 'date'].strftime('%b %d')}")

#-----------------------------------------------------------#

# --- Save CSVs ---
if not os.path.exists('data'):
    os.makedirs('data')

df1.to_csv('data/surat_weather_mar1_10.csv', index=False)
df2.to_csv('data/surat_weather_mar11_20.csv', index=False)

# Combined CSV with period label
df1['period'] = 'Mar 1–10'
df2['period'] = 'Mar 11–20'
combined = pd.concat([df1, df2], ignore_index=True)
combined.to_csv('data/surat_weather_combined.csv', index=False)

print("\nData saved to data/ folder.")