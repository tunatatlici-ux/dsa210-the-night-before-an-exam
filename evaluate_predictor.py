"""Check the six-hour exam predictor on later nights."""
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# 1. Match sleep and heart rate records by date
sleep = pd.read_excel("DSA210_Exam_Calendar_Clean.xlsx", sheet_name="Nightly_Data")
heart = pd.read_excel("DSA210_Heart_Rate.xlsx", sheet_name="Heart_Rate")

heart = heart[heart["hours_with_data"] == 6]
heart = heart[["night_date", "hr_6h_mean_bpm"]]
data = pd.merge(sleep, heart, on="night_date")

# 2. Convert times to minutes
# For example, 23:30 is -30 minutes and 00:30 is 30 minutes.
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

data = data.sort_values("night_date")
X = data[["hr_6h_mean_bpm", "bedtime", "wake_time"]]
y = data["exam_next_day"]

# Train only on earlier nights. Keep the last 20% for testing.
cut = int(0.8 * len(data))
scaler = StandardScaler()
train = scaler.fit_transform(X.iloc[:cut])
test = scaler.transform(X.iloc[cut:])
model = LogisticRegression()
model.fit(train, y.iloc[:cut])

actual = y.iloc[cut:]
predicted = model.predict(test)

print("Training nights:", cut, "Exam nights:", y.iloc[:cut].sum())
print("Test nights:", len(actual), "Exam nights:", actual.sum())
print("Confusion matrix (rows = actual, columns = predicted, 0 first)")
print(confusion_matrix(actual, predicted, labels=[0, 1]))
print("Accuracy:", round(accuracy_score(actual, predicted) * 100, 2), "%")
print("Precision:", round(precision_score(actual, predicted, zero_division=0) * 100, 2), "%")
print("Recall:", round(recall_score(actual, predicted) * 100, 2), "%")
print("F1 score:", round(f1_score(actual, predicted) * 100, 2), "%")

# Compare with always guessing no exam.
baseline = [0] * len(actual)
print("Baseline accuracy:", round(accuracy_score(actual, baseline) * 100, 2), "%")
