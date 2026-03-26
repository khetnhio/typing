#!/usr/bin/env python3
"""
Enhanced test script to validate typing test stats calculations with focus on LIVE TRACKING issues.
This script specifically tests the error counting and live statistics that appear during typing
and on the test results page, which were the main source of inconsistencies.
"""

import json
import os
import re
from utils import calculate_word_accuracy, calculate_cpm, calculate_wpm

def simulate_error_detection(target_text, user_input_sequence):
    """
    Simulate the JavaScript error detection logic to test for phantom errors.
    
    Args:
        target_text: The target phrase
        user_input_sequence: List of user inputs simulating typing progression
        
    Returns:
        List of detected errors
    """
    error_history = []
    last_input_length = 0
    
    for step, current_input in enumerate(user_input_sequence):
        current_length = len(current_input)
        
        # Simulate backspacing (remove errors beyond current input)
        if current_length < last_input_length:
            error_history = [e for e in error_history if e['position'] < current_length]
        
        # Detect new errors when text is being added
        if current_length > last_input_length:
            if current_length <= len(target_text):
                last_char = current_input[current_length - 1]
                expected_char = target_text[current_length - 1]
                
                if last_char != expected_char:
                    # Check if we already have an error at this position
                    existing_error = any(e['position'] == current_length - 1 for e in error_history)
                    if not existing_error:
                        error_history.append({
                            'position': current_length - 1,
                            'step': step,
                            'typed_char': last_char,
                            'expected_char': expected_char
                        })
            else:
                # User typed beyond the target text length - this is an error
                last_char = current_input[current_length - 1]
                existing_error = any(e['position'] == current_length - 1 for e in error_history)
                if not existing_error:
                    error_history.append({
                        'position': current_length - 1,
                        'step': step,
                        'typed_char': last_char,
                        'expected_char': '[END]'
                    })
        
        # Clean up corrected errors
        error_history = [e for e in error_history 
                        if e['position'] >= current_length or 
                        (e['position'] < len(current_input) and 
                         e['position'] < len(target_text) and
                         current_input[e['position']] != target_text[e['position']])]
        
        last_input_length = current_length
    
    return error_history

def test_live_error_tracking():
    """Test live error tracking scenarios that could cause phantom errors"""
    print("Testing live error tracking scenarios...")
    
    test_cases = [
        {
            'name': 'Perfect typing - no errors',
            'target': 'hello world',
            'sequence': ['h', 'he', 'hel', 'hell', 'hello', 'hello ', 'hello w', 'hello wo', 'hello wor', 'hello worl', 'hello world'],
            'expected_errors': 0
        },
        {
            'name': 'Single typo with correction',
            'target': 'hello world',
            'sequence': ['h', 'he', 'hel', 'helx', 'hel', 'hell', 'hello', 'hello ', 'hello w', 'hello wo', 'hello wor', 'hello worl', 'hello world'],
            'expected_errors': 0  # Should be 0 after correction
        },
        {
            'name': 'Multiple typos with corrections',
            'target': 'hello world',
            'sequence': ['h', 'x', '', 'h', 'he', 'hex', 'he', 'hel', 'hell', 'hello', 'hello ', 'hello x', 'hello ', 'hello w', 'hello wo', 'hello wor', 'hello worl', 'hello world'],
            'expected_errors': 0  # Should be 0 after all corrections
        },
        {
            'name': 'Uncorrected errors',
            'target': 'hello world',
            'sequence': ['h', 'he', 'hel', 'helx', 'helxo', 'helxo ', 'helxo w', 'helxo wo', 'helxo wor', 'helxo worl', 'helxo world'],
            'expected_errors': 1  # One uncorrected error
        },
        {
            'name': 'Typing beyond target length',
            'target': 'hello',
            'sequence': ['h', 'he', 'hel', 'hell', 'hello', 'hello ', 'hello w', 'hello wo'],
            'expected_errors': 3  # Three extra characters
        }
    ]
    
    for i, test_case in enumerate(test_cases):
        errors = simulate_error_detection(test_case['target'], test_case['sequence'])
        error_count = len(errors)
        
        status = "✓" if error_count == test_case['expected_errors'] else "✗"
        print(f"  Test {i+1} ({test_case['name']}): {status}")
        print(f"    Expected {test_case['expected_errors']} errors, got {error_count}")
        
        if error_count != test_case['expected_errors']:
            print(f"    Target: '{test_case['target']}'")
            print(f"    Final input: '{test_case['sequence'][-1]}'")
            print(f"    Detected errors: {errors}")
            print()

def test_live_stats_consistency():
    """Test consistency of live statistics calculations"""
    print("\nTesting live stats consistency...")
    
    # Simulate a typing session with known parameters
    target_phrase = "the quick brown fox jumps over the lazy dog"
    
    # Simulate typing sessions with different patterns
    test_sessions = [
        {
            'name': 'Steady typing',
            'chars_per_second': 5,  # 60 CPM, 12 WPM
            'error_rate': 0
        },
        {
            'name': 'Fast typing with errors',
            'chars_per_second': 8,  # 480 CPM, 96 WPM
            'error_rate': 0.1  # 10% error rate
        },
        {
            'name': 'Slow careful typing',
            'chars_per_second': 2,  # 120 CPM, 24 WPM
            'error_rate': 0.02  # 2% error rate
        }
    ]
    
    for session in test_sessions:
        print(f"  Testing {session['name']}:")
        
        # Calculate expected stats
        expected_cpm = session['chars_per_second'] * 60
        expected_wpm = expected_cpm / 5
        
        # Show both raw and error-adjusted expectations
        if session['error_rate'] > 0:
            expected_cpm_adjusted = expected_cpm * (1 - session['error_rate'])
            expected_wpm_adjusted = expected_wpm * (1 - session['error_rate'])
            print(f"    Raw Expected: {expected_cpm} CPM, {expected_wpm:.1f} WPM")
            print(f"    Adjusted for {session['error_rate']*100}% errors: {expected_cpm_adjusted:.1f} CPM, {expected_wpm_adjusted:.1f} WPM")
        else:
            print(f"    Expected: {expected_cpm} CPM, {expected_wpm:.1f} WPM")
        
        # Simulate time progression
        total_time = len(target_phrase) / session['chars_per_second']
        correct_chars = len(target_phrase) * (1 - session['error_rate'])
        
        actual_cpm = correct_chars / (total_time / 60)
        actual_wpm = actual_cpm / 5
        
        print(f"    Calculated: {actual_cpm:.1f} CPM, {actual_wpm:.1f} WPM")
        
        # Check for reasonableness
        cpm_diff = abs(actual_cpm - expected_cpm * (1 - session['error_rate']))
        wpm_diff = abs(actual_wpm - expected_wpm * (1 - session['error_rate']))
        
        status = "✓" if cpm_diff < 10 and wpm_diff < 2 else "✗"
        print(f"    Status: {status}")
        
        if cpm_diff >= 10 or wpm_diff >= 2:
            print(f"    WARNING: Large difference in calculated vs expected stats")
        print()

def test_speed_calculations():
    """Test CPM and WPM calculations"""
    print("\nTesting speed calculations...")
    
    # Test cases: (text, time_taken, expected_cpm_range, expected_wpm_range)
    test_cases = [
        ("hello world", 60, (11, 11), (2, 2)),  # 11 chars in 60s = 11 CPM, 2.2 WPM
        ("hello world", 30, (22, 22), (4, 5)),  # 11 chars in 30s = 22 CPM, 4.4 WPM
        ("", 60, (0, 0), (0, 0)),  # Empty text
        ("a", 0.1, (600, 600), (120, 120)),  # Very fast typing
        ("a" * 1000, 1, (60000, 60000), (12000, 12000)),  # Very long text, very fast
    ]
    
    for i, (text, time_taken, cpm_range, wpm_range) in enumerate(test_cases):
        cpm = calculate_cpm(text, time_taken)
        wpm = calculate_wpm(len(text), time_taken)
        
        cpm_ok = cpm_range[0] <= cpm <= cpm_range[1]
        wpm_ok = wpm_range[0] <= wpm <= wpm_range[1]
        
        status = "✓" if cpm_ok and wpm_ok else "✗"
        print(f"  Test {i+1}: {status} CPM: {cpm}, WPM: {wpm}")
        if not (cpm_ok and wpm_ok):
            print(f"    Text: '{text[:20]}{'...' if len(text) > 20 else ''}' ({len(text)} chars)")
            print(f"    Time: {time_taken}s")
            print(f"    Expected CPM: {cpm_range}, Expected WPM: {wpm_range}")

def analyze_debug_data_for_live_issues():
    """Analyze debug data specifically for live tracking inconsistencies"""
    print("\nAnalyzing debug data for live tracking issues...")
    
    if not os.path.exists("typing_debug.json"):
        print("  No debug data file found. Run some typing tests first.")
        return
    
    try:
        with open("typing_debug.json", "r") as f:
            debug_data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"  ❌ JSON decode error in debug file: {e}")
        print("  The debug file may be corrupted. Try clearing it from the stats page.")
        return
    except Exception as e:
        print(f"  ❌ Error reading debug file: {e}")
        return
    
    if not debug_data:
        print("  No debug data available.")
        return
    
    print(f"  Found {len(debug_data)} debug entries.")
    
    # Group entries by session
    sessions = {}
    for entry in debug_data:
        session_id = entry.get('session_id', 'unknown')
        if session_id not in sessions:
            sessions[session_id] = []
        sessions[session_id].append(entry)
    
    print(f"  Found {len(sessions)} typing sessions in debug data.")
    
    # Analyze each session for inconsistencies
    issues_found = 0
    
    for session_id, entries in sessions.items():
        print(f"\n  Session {session_id[:8]}...")
        
        # Sort entries by timestamp
        entries.sort(key=lambda x: x.get('timestamp', ''))
        
        # Look for check_input entries (live tracking)
        check_inputs = [e for e in entries if e.get('event_type') == 'check_input_result']
        
        if not check_inputs:
            print("    No live tracking data found.")
            continue
        
        # Analyze live tracking progression
        prev_accuracy = None
        prev_correct_words = None
        prev_completed_words = None
        
        for i, entry in enumerate(check_inputs):
            data = entry.get('data', {})
            accuracy = data.get('accuracy', 0)
            correct_words = data.get('correct_words', 0)
            completed_words = data.get('completed_words', 0)
            total_words = data.get('total_words', 0)
            input_length = data.get('input_length', 0)
            
            # Check for impossible accuracy drops
            if prev_accuracy is not None and accuracy < prev_accuracy - 50:
                print(f"    ⚠️  Large accuracy drop: {prev_accuracy}% → {accuracy}% (step {i})")
                issues_found += 1
            
            # Check for decreasing correct words (shouldn't happen)
            if prev_correct_words is not None and correct_words < prev_correct_words:
                print(f"    ⚠️  Correct words decreased: {prev_correct_words} → {correct_words} (step {i})")
                issues_found += 1
            
            # Check for impossible values
            if correct_words > total_words:
                print(f"    ⚠️  More correct words than total: {correct_words}/{total_words} (step {i})")
                issues_found += 1
            
            if accuracy > 100 or accuracy < 0:
                print(f"    ⚠️  Invalid accuracy: {accuracy}% (step {i})")
                issues_found += 1
            
            # Check word status consistency
            word_statuses = data.get('word_statuses_summary', {})
            status_total = sum(word_statuses.values())
            if status_total != total_words and total_words > 0:
                print(f"    ⚠️  Word status mismatch: {status_total} statuses for {total_words} words (step {i})")
                issues_found += 1
            
            prev_accuracy = accuracy
            prev_correct_words = correct_words
            prev_completed_words = completed_words
        
        # Check final vs completion consistency
        completion_entries = [e for e in entries if e.get('event_type') == 'complete_test_result']
        if completion_entries and check_inputs:
            final_live = check_inputs[-1].get('data', {})
            final_result = completion_entries[0].get('data', {}).get('final_result', {})
            
            live_accuracy = final_live.get('accuracy', 0)
            final_accuracy = final_result.get('accuracy', 0)
            
            if abs(live_accuracy - final_accuracy) > 5:
                print(f"    ⚠️  Live vs final accuracy mismatch: {live_accuracy}% vs {final_accuracy}%")
                issues_found += 1
    
    if issues_found == 0:
        print("\n  ✅ No live tracking issues detected in debug data!")
    else:
        print(f"\n  ❌ Found {issues_found} potential live tracking issues.")

def check_debug_data():
    """Check if debug data exists and show summary"""
    print("\nChecking debug data...")
    
    if not os.path.exists("typing_debug.json"):
        print("  No debug data file found.")
        return
    
    try:
        with open("typing_debug.json", "r") as f:
            debug_data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"  ❌ JSON decode error in debug file: {e}")
        print("  The debug file may be corrupted. Try clearing it from the stats page or deleting typing_debug.json")
        return
    except Exception as e:
        print(f"  ❌ Error reading debug file: {e}")
        return
    
    if not debug_data:
        print("  No debug data.")
        return
    
    print(f"  Found {len(debug_data)} debug entries.")
    
    # Count event types
    event_counts = {}
    for entry in debug_data:
        event_type = entry.get('event_type', 'unknown')
        event_counts[event_type] = event_counts.get(event_type, 0) + 1
    
    print("  Event type breakdown:")
    for event_type, count in event_counts.items():
        print(f"    {event_type}: {count}")

def quick_word_accuracy_test():
    """Quick test of basic word accuracy calculation"""
    print("Testing basic word accuracy calculation...")
    
    test_cases = [
        (['hello', 'world'], ['hello', 'world'], 100.0),
        (['hello', 'world'], ['hello', 'word'], 50.0),
        (['hello'], ['hello', 'world'], 50.0),
    ]
    
    all_passed = True
    for i, (typed, target, expected) in enumerate(test_cases):
        result = calculate_word_accuracy(typed, target)
        status = "✓" if abs(result - expected) < 0.1 else "✗"
        print(f"  Test {i+1}: {status} {result:.1f}% (expected {expected:.1f}%)")
        if abs(result - expected) >= 0.1:
            all_passed = False
    
    return all_passed

if __name__ == "__main__":
    print("=== Enhanced Typing Test Live Tracking Debug Tool ===")
    print("Focus: Error counting and live statistics inconsistencies\n")
    
    # Quick basic tests
    basic_ok = quick_word_accuracy_test()
    print()
    
    # Main live tracking tests
    test_live_error_tracking()
    test_live_stats_consistency()
    
    # Analyze actual debug data from typing sessions
    analyze_debug_data_for_live_issues()
    check_debug_data()
    
    print("\n=== Debug Complete ===")
    if basic_ok:
        print("✅ Basic calculations are working correctly.")
    else:
        print("❌ Issues found in basic calculations - check utils.py")
    
    print("\nTo troubleshoot live tracking issues:")
    print("1. Run a few typing tests (especially with some typos and corrections)")
    print("2. Check the debug panel on /stats page")
    print("3. Run this script again to analyze the debug data")
    print("4. Look for ⚠️ warning signs in the analysis above")
    print("\n🔧 If you see JSON decode errors:")
    print("- Delete the typing_debug.json file: rm typing_debug.json")
    print("- Or clear debug data from the stats page")
    print("- Then run some typing tests to generate fresh debug data") 