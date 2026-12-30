# Please run this file in the same folder as the two Excel files in my github link!!

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

# 1. Matching sleep and heart rate records by date
sleep = pd.read_excel("DSA210_Exam_Calendar_Clean.xlsx", sheet_name="Nightly_Data")
heart = pd.read_excel("DSA210_Heart_Rate.xlsx", sheet_name="Heart_Rate")

heart = heart[heart["hours_with_data"] == 6]
heart = heart[["night_date", "hr_6h_mean_bpm"]]
data = pd.merge(sleep, heart, on="night_date")

# 2. Convert times to minutes
bedtimes = []
for time in data["sleep_start"]:
    minutes = time.hour * 60 + time.minute
    if time.hour >= 12:
        minutes = minutes - 1440
    bedtimes.append(minutes)

wake_times = []
for time in data["sleep_end"]:
    minutes = time.hour * 60 + time.minute
    wake_times.append(minutes)

data["bedtime"] = bedtimes
data["wake_time"] = wake_times

# 3. Train the model on my past nights
X = data[["hr_6h_mean_bpm", "bedtime", "wake_time"]]
y = data["exam_next_day"]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
model = LogisticRegression()
model.fit(X_scaled, y)

# 4. Enter a new night (input)
low = data["hr_6h_mean_bpm"].min()
high = data["hr_6h_mean_bpm"].max()

while True:
    answer = input("Average heart rate in the 6 hours before sleep: ")
    answer = answer.strip().replace(",", ".")
    if answer.replace(".", "", 1).isdecimal():
        bpm = float(answer)
        if low <= bpm <= high:
            break
    print("Enter a number in my recorded range, about 72 to 151 bpm.")

# Use the same function for both times
def read_time(question):
    while True:
        answer = input(question).strip()
        if len(answer) == 5 and answer[2] == ":":
            hour = answer[:2]
            minute = answer[3:]
            if hour.isdecimal() and minute.isdecimal():
                if int(hour) < 24 and int(minute) < 60:
                    return int(hour) * 60 + int(minute)
        print("Use a time like 23:30 or 07:15.")

while True:
    bed = read_time("When did you fall asleep (HH:MM)? ")
    wake = read_time("When did you wake up (HH:MM)? ")
    if bed >= 12 * 60:
        bed = bed - 1440
    if 0 < wake - bed < 1440:
        break
    print("Check your sleep and wake-up times.")

# 5. Class 1 means I had an exam on the day I woke up
new_night = pd.DataFrame([[bpm, bed, wake]], columns=X.columns)
new_scaled = scaler.transform(new_night)
probabilities = model.predict_proba(new_scaled)
percent = round(probabilities[0][1] * 100, 1)

print("Estimated chance of an exam today:", percent, "%")
print("Exam nights in my data:", y.sum(), "out of", len(data))
print("This is just a rough estimate based on my own records its for my own data you can add your excel data here and try it for yourself! :).")
