# The Night Before an Exam
**Tuna Tatlıcı · DSA210 Project**

I wanted to see whether my sleep habits change before exams. I used my Apple Watch sleep and heart rate data and matched it with exam dates from my calendar.

## Data
My dataset contains 388 nights. I had complete sleep and heart rate records for 29 of my 34 exam dates. I compared these with the other 359 nights.

## Initial Findings
On average, I slept 5.68 hours before exams and 7.40 hours on other nights. I also fell asleep later before exams, around 02:26 compared with 01:44.

My average heart rate during the hour before sleep was 87.94 bpm before exams and 83.74 bpm on other nights. However, the difference was not statistically significant in my hypothesis test, so I cannot say that my heart rate was consistently higher before exams.

Overall, my sleep duration and sleep timing showed clearer differences than my heart rate. These are personal observations, and other parts of my routine may also have affected the results.

## Project Files

- [Exploratory Data Analysis](Tuna_Exploratory_Data_Analysis.ipynb)
- [Hypothesis Testing](Tuna_Hypothesis_Testing.ipynb)
- [Machine Learning](Tuna_Machine_Learning.ipynb)
- `sleep.csv` contains the data used in the analyses.

## Project Status
This project is in progress. So far, I have explored my data, tested differences between exam and other nights, and compared classification models. The models had difficulty identifying exam nights, partly because the test data contained many more non-exam nights.
