# The Night Before an Exam

Tuna Tatlıcı DSA210 Project Sabancı University

[View my final presentation (PDF)](Tuna_DSA210_project.pdf)

After thinking for a while I usually feel like I sleep less the night before an exam. I wanted to see how much sleep I actually lose and whether I could tell from my Apple Watch data which nights came before exams.

## My data

I matched my Apple Watch records with my exam calendar from 17 October 2025 to 7 December 2026. If I fell asleep after midnight and had an exam that morning, I still counted it as the night before the exam.

I had complete sleep and heart rate data for 29 of my 34 exam dates. That left me with **388 nights** in total. The other 359 nights include weekends and holidays.

## What I found

![Sleep duration for 29 nights before exams and 359 other nights](sleep_duration.png)

| Average | Before exams (29 nights) | Other nights (359 nights) |
|---|---:|---:|
| Sleep duration | 5.68 hours | 7.40 hours |
| Time I fell asleep | 02:26 | 01:44 |
| Heart rate in the hour before sleep | 87.94 bpm | 83.74 bpm |

I found out that I slept about **1 hour and 44 minutes less** before exams. What surprised me was that I only fell asleep 42 minutes later. So I checked when my sleep ended, too. On exam days, my watch recorded the end of my sleep **72 minutes earlier** on average. The time between falling asleep and waking up includes time I spent awake.

## Did the day of the week matter?

I wanted to account for my weekly routine. I matched each night before an exam with a night on the same day of the week, one or two weeks away. I used each comparison night once.

I slept less in **24 of the 29 pairs**. With this smaller comparison group, the average gap grew to 2 hours and 4 minutes. I also fell asleep 41 minutes later. Both differences were statistically significant in two-sided paired t-tests (both p < 0.001, with a cutoff of 0.0167 for three tests).

My heart rate before sleep was 4.38 bpm higher on average in the matched comparison. The evidence was less clear here (p = 0.066, 95% confidence interval from −0.31 to 9.07 bpm).

## Could I recognize an exam night?

I trained the models on the first 310 nights and tested them on the last 78. I used sleep duration, the time I fell asleep and my average heart rate in the hour before sleep. Since I only know my total sleep time when I wake up, I classified each night the next morning.

| Method | Exam nights found | False alarms | Accuracy |
|---|---:|---:|---:|
| Always guess “no exam” | 0 of 4 | 0 | 94.9% |
| Logistic regression | 0 of 4 | 0 | 94.9% |
| Decision tree | 2 of 4 | 2 | 94.9% |

All three methods got 74 nights right. Only the decision tree found any exam nights, and half of its exam predictions were wrong. With just four exam nights in the test set, one more correct prediction would change recall by 25 percentage points.

## What I took away

Across all 388 nights, I slept less than six hours 67 times. Only 14 of those nights came before exams. That helps explain why I could see a clear difference in the averages but still had trouble identifying individual exam nights.

![Of 67 nights under six hours, 14 came before exams and 53 did not](short_nights.png)

These are my own records. Some exams were only a day apart, and I had already explored the full dataset before training the models. Next semester, I’d like to record exam start times to see if I lose more sleep before early exams.

## Try the exam predictor!

I wanted to make it more interactive so I also made a small [Python script](exam_predictor.py) to try out different nights. It uses a separate logistic regression model trained on my records. The percentage is a rough estimate of whether I had an exam on the day I woke up.

Keep `DSA210_Exam_Calendar_Clean.xlsx` and `DSA210_Heart_Rate.xlsx` in the same folder as the script. From that folder, run

```bash
python -m pip install pandas openpyxl scikit-learn
python exam_predictor.py
```

Please dont forget to enter your average heart rate for the **six hours before sleep**, then the times you fell asleep and woke up. For example, try `95`, `02:30` and `07:30`.

![Example run with 95 bpm, 02:30 and 07:30. The estimate was 35.2%.](predictor_demo.png)

### How well did the predictor work?

The notebook uses one hour of heart rate data. For this script, I needed at least one reading in each of the six hours before sleep. That left 180 nights, including 21 before exams. I trained the model on the first 144 nights and tested it on the last 36. I used a 50% cutoff to decide whether to count a night as an exam night.

| Accuracy | Precision | Recall | F1 score |
|---:|---:|---:|---:|
| 94.44% | 100% | 33.33% | 50% |

The model got 34 of 36 nights right. I could have gotten 33 right just by guessing “no exam” every time. The model predicted an exam only once, and it was right. That explains the 100% precision. It still missed two of the three exam nights, so I’d want to try it again with more exams.

Run [evaluate_predictor.py](evaluate_predictor.py) with `python evaluate_predictor.py` in the same folder to repeat the test. The interactive demo uses all 180 nights.

## Notebooks that used: 

1. [Exploratory data analysis](Tuna_Exploratory_Data_Analysis.ipynb) compares all 388 nights.
2. [Hypothesis testing](Tuna_Hypothesis_Testing.ipynb) explains how I matched the 29 pairs and tested the differences.
3. [Machine learning](Tuna_Machine_Learning.ipynb) compares the models and shows their confusion matrices.

To run the notebooks, keep [sleep.csv](sleep.csv) in the same folder and leave the rows in chronological order. I used Python with pandas, Matplotlib, SciPy and scikit-learn.
Thank you!
