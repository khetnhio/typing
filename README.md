# Typing Test App

Web app for typing practice: timed tests, leveled training, a history of your runs, and a separate knowledge quiz.

## Home (typing test)

The home screen shows one passage at a time. Choose a mode—words, numbers, or symbols—to change what kind of text you copy. When you type, letters are highlighted as matching or not, and stats update as you go: elapsed time, speed in characters and words per minute, and accuracy. Finishing a run records the result; you can start a new test to get another random passage without leaving the page.

## Training

Training uses the same typing interface as the home test, but the text is picked for a specific skill. Levels cover the home row, the other letter rows, punctuation, capitalization, numbers, and special characters, in a fixed order you can step through. Each level uses shorter, repetitive lines aimed at that part of the keyboard.

## Statistics

Statistics lists typing tests you have already finished: when you ran them, mode, speed, accuracy, time, and related details. You can clear this history from the app if you want to reset the list.

## Test results

A separate page that turns your saved typing history into charts and a more detailed view (for example speed over time). The Statistics page is more of a summary and table; Test results leans toward graphs and analysis.

## Quiz

The quiz is multiple choice: each session is 20 questions drawn from a larger pool, with a mix of easier and harder items. After you submit, you get a score and a short record is kept so you can refer back to past attempts.

## Run

You need Python installed. From the project directory:

```bash
pip install -r requirements.txt
python app.py
```

Then open the URL printed in the terminal (often `http://127.0.0.1:5000`). Typing history and quiz history are stored as JSON files in this folder while you use the app.
