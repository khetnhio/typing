import time
import random
from typing_prompts import TYPING_PROMPTS, NUMBER_PROMPTS, SPECIAL_CHAR_PROMPTS
from training_typing_prompts import TRAINING_LEVELS

def generate_phrase(test_type='regular', min_length=30, max_length=100):
    """
    Selects a random phrase from our predefined list of typing prompts
    
    Args:
        test_type: Type of test - 'regular', 'numbers', or 'special_chars'
        min_length: Minimum character length (used for filtering if needed)
        max_length: Maximum character length (used for filtering if needed)
    
    Returns:
        A string containing the generated phrase
    """
    # Select the appropriate prompt list based on test type
    if test_type == 'numbers':
        prompts = NUMBER_PROMPTS
    elif test_type == 'special_chars':
        prompts = SPECIAL_CHAR_PROMPTS
    else:  # default to 'regular'
        prompts = TYPING_PROMPTS
    
    # Get a random phrase from the selected list
    return random.choice(prompts)

def calculate_cpm(text, time_taken):
    """
    Calculate characters per minute (CPM)
    
    Args:
        text: The text that was typed
        time_taken: Time taken in seconds
    
    Returns:
        CPM value (characters per minute)
    """
    if time_taken <= 0:
        return 0
    
    char_count = len(text)
    minutes = time_taken / 60
    return int(char_count / minutes)

def calculate_word_accuracy(typed_words, target_words):
    """
    Calculate word-based accuracy
    
    Args:
        typed_words: List of words that were typed by the user
        target_words: List of target words that should have been typed
    
    Returns:
        Accuracy percentage (0-100)
    """
    if not target_words:
        return 0.0
    
    correct_count = 0
    min_length = min(len(typed_words), len(target_words))
    
    for i in range(min_length):
        if typed_words[i] == target_words[i]:
            correct_count += 1
    
    return (correct_count / len(target_words)) * 100

def calculate_wpm(correct_chars, time_taken):
    """
    Calculate words per minute (WPM) based on correct characters
    Standard calculation: (correct_chars / 5) / (time_taken / 60)
    
    Args:
        correct_chars: Number of correctly typed characters
        time_taken: Time taken in seconds
    
    Returns:
        WPM value (words per minute)
    """
    if time_taken <= 0:
        return 0
    
    # Standard WPM calculation: divide by 5 (average word length) and convert to minutes
    minutes = time_taken / 60
    words = correct_chars / 5
    return int(words / minutes)

def generate_training_phrase(level='home_row'):
    """
    Selects a random phrase from training prompts based on difficulty level
    
    Args:
        level: Training level - 'home_row', 'home_second', 'home_second_third', 
               'punctuation', 'capitalization', 'numbers', or 'special_chars'
    
    Returns:
        A string containing the generated training phrase
    """
    if level in TRAINING_LEVELS:
        prompts = TRAINING_LEVELS[level]['prompts']
        return random.choice(prompts)
    else:
        # Default to home row if invalid level
        prompts = TRAINING_LEVELS['home_row']['prompts']
        return random.choice(prompts) 