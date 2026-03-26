from flask import Flask, render_template, request, jsonify, session
import time
import json
import os
import random
from datetime import datetime
from utils import generate_phrase, generate_training_phrase, calculate_word_accuracy
from training_typing_prompts import TRAINING_LEVELS, TRAINING_LEVEL_ORDER
from quiz_questions import QUIZ_DATA
import uuid
import logging

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

HISTORY_FILE = "typing_history.json"
QUIZ_HISTORY_FILE = "quiz_history.json"
DEBUG_LOG_FILE = "typing_debug.json"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

VALID_TEST_TYPES = ['regular', 'numbers', 'special_chars']


# ---------------------------------------------------------------------------
# File helpers
# ---------------------------------------------------------------------------

def load_json_file(filepath):
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_json_file(filepath, data):
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def load_history():
    return load_json_file(HISTORY_FILE)


def save_history(history):
    save_json_file(HISTORY_FILE, history)


def load_quiz_history():
    return load_json_file(QUIZ_HISTORY_FILE)


def save_quiz_history(history):
    save_json_file(QUIZ_HISTORY_FILE, history)


# ---------------------------------------------------------------------------
# Session / request helpers
# ---------------------------------------------------------------------------

def resolve_test_type():
    """Resolve test type from query params → session → default."""
    test_type = request.args.get('test_type')
    if test_type in VALID_TEST_TYPES:
        return test_type
    if session.get('test_type') in VALID_TEST_TYPES:
        return session['test_type']
    return 'regular'


def resolve_training_level():
    """Resolve training level from query params → session → default."""
    level = request.args.get('level')
    if level and level in TRAINING_LEVELS:
        return level
    if session.get('training_level') in TRAINING_LEVELS:
        return session['training_level']
    return 'home_row'


def init_test_session(test_type):
    """Clear the session and set up a fresh typing test."""
    session.clear()
    session['test_type'] = test_type
    phrase = generate_phrase(test_type=test_type)
    session['phrase'] = phrase
    session['words'] = phrase.split()
    session['test_id'] = str(uuid.uuid4())
    session['start_time'] = None
    session['completed'] = False
    return phrase


def init_training_session(level):
    """Clear the session and set up a fresh training test."""
    session.clear()
    session['training_level'] = level
    session['test_type'] = 'training'
    phrase = generate_training_phrase(level=level)
    session['phrase'] = phrase
    session['words'] = phrase.split()
    session['test_id'] = str(uuid.uuid4())
    session['start_time'] = None
    session['completed'] = False
    return phrase


def calculate_test_results(typed_text, target_words, target_phrase, time_taken, test_type):
    """Authoritative server-side result calculation."""
    typed_words = typed_text.split()
    accuracy = calculate_word_accuracy(typed_words, target_words)

    correct_words = 0
    correct_chars = 0
    for i, target_word in enumerate(target_words):
        if i < len(typed_words) and typed_words[i] == target_word:
            correct_words += 1
            correct_chars += len(target_word)
            if i < len(target_words) - 1:
                correct_chars += 1  # space between words

    if time_taken > 0:
        cpm = int(correct_chars / (time_taken / 60))
        wpm = int((correct_chars / 5) / (time_taken / 60))
    else:
        cpm = 0
        wpm = 0

    return {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "test_type": test_type,
        "phrase_length": len(target_phrase),
        "cpm": cpm,
        "wpm": wpm,
        "time": round(time_taken, 2),
        "accuracy": round(accuracy, 1),
        "correct_words": correct_words,
        "total_words": len(target_words),
        "typed_text": typed_text,
    }


def get_balanced_quiz_questions():
    """Select 20 questions with a balanced difficulty mix: 7 easy, 6 medium, 7 hard."""
    easy = [q for q in QUIZ_DATA if q['difficulty'] == 'easy']
    medium = [q for q in QUIZ_DATA if q['difficulty'] == 'medium']
    hard = [q for q in QUIZ_DATA if q['difficulty'] == 'hard']

    selected = (
        random.sample(easy, min(7, len(easy)))
        + random.sample(medium, min(6, len(medium)))
        + random.sample(hard, min(7, len(hard)))
    )
    random.shuffle(selected)
    return selected


# ---------------------------------------------------------------------------
# Routes – Typing Test
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    test_type = resolve_test_type()
    phrase = init_test_session(test_type)
    return render_template(
        'index.html',
        phrase=phrase,
        words=session['words'],
        test_type=test_type,
    )


@app.route('/new_test')
def new_test():
    test_type = resolve_test_type()
    phrase = init_test_session(test_type)
    return jsonify({
        'status': 'success',
        'phrase': phrase,
        'words': session['words'],
        'test_type': test_type,
    })


@app.route('/start_test', methods=['POST'])
def start_test():
    """Record the server-side start timestamp (called once per test)."""
    if session.get('start_time') is None:
        session['start_time'] = time.time()
        return jsonify({'status': 'started', 'start_time': session['start_time']})
    return jsonify({'status': 'already_started'})


@app.route('/submit_test', methods=['POST'])
def submit_test():
    """Accept the user's final typed text and persist results."""
    if session.get('completed'):
        return jsonify({'error': 'Test already completed'})

    data = request.get_json()
    typed_text = data.get('typed_text', '').strip()
    client_elapsed = data.get('elapsed_time', 0)

    target_words = session.get('words', [])
    target_phrase = session.get('phrase', '')
    test_type = session.get('test_type', 'regular')

    if not target_words:
        return jsonify({'error': 'No active test session'})

    if session.get('start_time'):
        time_taken = time.time() - session['start_time']
    elif client_elapsed > 0:
        time_taken = client_elapsed
    else:
        # Same-millisecond finish (e.g. paste) can report 0s; /start_test may not have
        # committed session yet, so server start_time can be missing.
        time_taken = 0.001

    result = calculate_test_results(
        typed_text, target_words, target_phrase, time_taken, test_type
    )

    history = load_history()
    history.append(result)
    save_history(history)

    session['completed'] = True
    session['result'] = result

    return jsonify({'status': 'completed', 'result': result})


# ---------------------------------------------------------------------------
# Routes – Training
# ---------------------------------------------------------------------------

@app.route('/training')
def training():
    level = resolve_training_level()
    phrase = init_training_session(level)
    return render_template(
        'training.html',
        phrase=phrase,
        words=session['words'],
        level=level,
        training_levels=TRAINING_LEVELS,
        level_order=TRAINING_LEVEL_ORDER,
    )


@app.route('/new_training_test')
def new_training_test():
    level = resolve_training_level()
    phrase = init_training_session(level)
    return jsonify({
        'status': 'success',
        'phrase': phrase,
        'words': session['words'],
        'level': level,
    })


# ---------------------------------------------------------------------------
# Routes – Statistics
# ---------------------------------------------------------------------------

@app.route('/stats')
def stats():
    history = load_history()
    return render_template('stats.html', history=history)


@app.route('/test_results')
def test_results():
    return render_template('test_results.html')


@app.route('/api/stats')
def api_stats():
    return jsonify(load_history())


@app.route('/api/clear_history', methods=['POST'])
def clear_history():
    try:
        save_history([])
        return jsonify({'status': 'success', 'message': 'History cleared successfully'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------------------------------------------------------------------
# Routes – Quiz
# ---------------------------------------------------------------------------

@app.route('/quiz')
def quiz():
    selected_questions = get_balanced_quiz_questions()
    quiz_hist = load_quiz_history()
    return render_template('quiz.html', questions=selected_questions, quiz_history=quiz_hist)


@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    data = request.get_json()
    answers = data.get('answers', [])
    questions = data.get('questions', [])

    if not questions:
        return jsonify({'error': 'Questions data missing from submission'}), 400
    if len(answers) != len(questions):
        return jsonify({'error': 'Invalid number of answers'}), 400

    score = 0
    results = []

    for question_data, user_answer in zip(questions, answers):
        is_correct = user_answer == question_data['correct']
        if is_correct:
            score += 1
        results.append({
            'question': question_data['question'],
            'user_answer': user_answer,
            'correct_answer': question_data['correct'],
            'options': question_data['options'],
            'difficulty': question_data.get('difficulty', 'medium'),
            'is_correct': is_correct,
        })

    percentage = (score / len(questions)) * 100

    quiz_result = {
        'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
        'score': score,
        'total': len(questions),
        'percentage': round(percentage, 1),
    }
    qh = load_quiz_history()
    qh.append(quiz_result)
    save_quiz_history(qh)

    return jsonify({
        'score': score,
        'total': len(questions),
        'percentage': round(percentage, 1),
        'results': results,
    })


@app.route('/api/quiz_history')
def api_quiz_history():
    return jsonify(load_quiz_history())


@app.route('/api/clear_quiz_history', methods=['POST'])
def clear_quiz_history_endpoint():
    try:
        save_quiz_history([])
        return jsonify({'status': 'success', 'message': 'Quiz history cleared'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------------------------------------------------------------------
# Routes – Debug (read-only, always available but never called on hot path)
# ---------------------------------------------------------------------------

@app.route('/api/debug_data')
def get_debug_data():
    try:
        debug_data = load_json_file(DEBUG_LOG_FILE)
        return jsonify({'status': 'success', 'debug_data': debug_data, 'count': len(debug_data)})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


@app.route('/api/clear_debug', methods=['POST'])
def clear_debug_data():
    try:
        if os.path.exists(DEBUG_LOG_FILE):
            os.remove(DEBUG_LOG_FILE)
        return jsonify({'status': 'success', 'message': 'Debug data cleared'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


# ---------------------------------------------------------------------------

if __name__ == '__main__':
    app.run(debug=True)
