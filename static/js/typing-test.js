class TypingTest {
    constructor(options = {}) {
        this.onComplete = options.onComplete || null;

        this.testStarted = false;
        this.testCompleted = false;
        this.currentInput = '';
        this.words = [];
        this.phrase = '';
        this.startTime = null;
        this.updateInterval = null;
        this._submitting = false;

        this.statsHistory = [];
        this.errorHistory = [];
        this.lastSecond = 0;
        this.lastInputLength = 0;

        // DOM element caches (populated in init)
        this.typingInput = null;
        this.wordDisplay = null;
        this.liveStats = null;
        this.wordElements = [];
        this.liveTimeEl = null;
        this.liveCPMEl = null;
        this.liveWPMEl = null;
        this.liveAccuracyEl = null;
        this.wordsProgressEl = null;
        this.progressBarEl = null;

        this.init();
    }

    init() {
        if (window.typingTestData) {
            this.phrase = window.typingTestData.phrase;
            this.words = window.typingTestData.words;
        }

        this.typingInput = document.getElementById('typingInput');
        this.wordDisplay = document.getElementById('wordDisplay');
        this.liveStats = document.getElementById('liveStats');

        this.liveTimeEl = document.getElementById('liveTime');
        this.liveCPMEl = document.getElementById('liveCPM');
        this.liveWPMEl = document.getElementById('liveWPM');
        this.liveAccuracyEl = document.getElementById('liveAccuracy');
        this.wordsProgressEl = document.getElementById('wordsProgress');
        this.progressBarEl = document.getElementById('progressBar');

        this.cacheWordElements();
        this.bindEvents();
        this.ensureInputFocus();
    }

    cacheWordElements() {
        this.wordElements = this.wordDisplay
            ? Array.from(this.wordDisplay.querySelectorAll('.word'))
            : [];
    }

    // ------------------------------------------------------------------
    // Focus management (single consolidated handler)
    // ------------------------------------------------------------------

    ensureInputFocus() {
        if (!this.typingInput) return;
        this.typingInput.focus();

        const self = this;
        function shouldIgnore(target) {
            const sel = document.querySelector('.test-type-selector');
            return sel && sel.contains(target);
        }

        document.addEventListener('click', (e) => {
            if (!self.testCompleted && !shouldIgnore(e.target)) {
                self.typingInput.focus();
            }
        });

        document.addEventListener('keydown', () => {
            if (!self.testCompleted) self.typingInput.focus();
        });

        this.typingInput.addEventListener('blur', () => {
            setTimeout(() => {
                if (self.testCompleted) return;
                if (shouldIgnore(document.activeElement)) return;
                self.typingInput.focus();
            }, 10);
        });
    }

    // ------------------------------------------------------------------
    // Event binding
    // ------------------------------------------------------------------

    bindEvents() {
        if (!this.typingInput) return;

        this.typingInput.addEventListener('input', (e) => {
            this.currentInput = this.normalizeInput(e.target.value);
            if (e.target.value !== this.currentInput) {
                e.target.value = this.currentInput;
                this.moveCursorToEnd();
            }
            requestAnimationFrame(() => {
                this.updateDisplayImmediate(this.currentInput);
            });
        });

        this.typingInput.addEventListener('keydown', (e) => {
            if (e.key === 'Tab') {
                e.preventDefault();
                return;
            }
            this.handleKeyDown(e);
        });
    }

    normalizeInput(value) {
        if (!value) return '';
        return value.replace(/\s+/g, ' ').replace(/^\s+/, '');
    }

    moveCursorToEnd() {
        if (!this.typingInput) return;
        const len = this.typingInput.value.length;
        this.typingInput.setSelectionRange(len, len);
    }

    getLockedBoundary(value) {
        const idx = value.lastIndexOf(' ');
        return idx >= 0 ? idx + 1 : 0;
    }

    handleKeyDown(e) {
        if (!this.typingInput || this.testCompleted) return;

        const value = this.typingInput.value;
        const selStart = this.typingInput.selectionStart ?? value.length;
        const selEnd = this.typingInput.selectionEnd ?? value.length;
        const hasSelection = selStart !== selEnd;
        const lockedBoundary = this.getLockedBoundary(value);
        const key = e.key.toLowerCase();

        // Keep caret anchored at the current editable word.
        if (e.key === 'ArrowLeft' || e.key === 'Home') {
            e.preventDefault();
            this.moveCursorToEnd();
            return;
        }

        // Prevent selecting/replacing previously locked words.
        if ((e.ctrlKey || e.metaKey) && (key === 'a' || key === 'x')) {
            e.preventDefault();
            return;
        }

        // Block leading/multiple spaces; a space locks the current word.
        if (e.key === ' ') {
            if (value.length === 0 || value.endsWith(' ')) {
                e.preventDefault();
                return;
            }
        }

        if (e.key === 'Backspace') {
            if ((hasSelection && selStart < lockedBoundary) || (!hasSelection && selStart <= lockedBoundary)) {
                e.preventDefault();
                this.moveCursorToEnd();
                return;
            }
        }

        if (e.key === 'Delete') {
            if ((hasSelection && selStart < lockedBoundary) || (!hasSelection && selStart < lockedBoundary)) {
                e.preventDefault();
                this.moveCursorToEnd();
            }
        }
    }

    // ------------------------------------------------------------------
    // Core display update (runs entirely on the client – no server call)
    // ------------------------------------------------------------------

    updateDisplayImmediate(input) {
        if (!this.testStarted && input.length > 0) {
            this.startTest();
        }
        if (!this.testStarted || this.testCompleted) return;

        if (this.checkForCompletion(input)) return;

        const typedWords = input.split(' ');
        if (input.endsWith(' ') && typedWords.length && typedWords[typedWords.length - 1] === '') {
            typedWords.pop();
        }

        let currentWordIndex = -1;

        for (let wordIndex = 0; wordIndex < this.wordElements.length; wordIndex++) {
            const element = this.wordElements[wordIndex];
            const letterElements = element.querySelectorAll('.letter');
            const targetWord = this.words[wordIndex];

            if (wordIndex === 0 || wordIndex < typedWords.length + 1) {
                for (const letter of letterElements) {
                    if (!letter.classList.contains('letter-pending')) {
                        letter.className = 'letter letter-pending';
                    }
                }
            }

            if (wordIndex < typedWords.length) {
                const typedWord = typedWords[wordIndex];
                const isCurrentWord =
                    (wordIndex === typedWords.length - 1 && !input.endsWith(' ')) ||
                    (wordIndex === typedWords.length && input.endsWith(' ') && wordIndex < this.words.length);

                if (isCurrentWord && wordIndex < this.words.length) {
                    currentWordIndex = wordIndex;
                    for (let li = 0; li < letterElements.length; li++) {
                        const letter = letterElements[li];
                        if (li < typedWord.length) {
                            const isCorrect = li < targetWord.length && typedWord[li] === targetWord[li];
                            const cls = isCorrect ? 'letter-correct' : 'letter-incorrect';
                            if (!letter.classList.contains(cls)) letter.className = `letter ${cls}`;
                        } else if (!letter.classList.contains('letter-pending')) {
                            letter.className = 'letter letter-pending';
                        }
                    }
                } else if (!isCurrentWord) {
                    const isWordCorrect = typedWord === targetWord;
                    const wCls = isWordCorrect ? 'word-correct' : 'word-incorrect';
                    element.className = `word ${wCls}`;
                    for (let li = 0; li < letterElements.length; li++) {
                        const letter = letterElements[li];
                        if (isWordCorrect) {
                            letter.className = 'letter letter-correct';
                        } else {
                            const chOk =
                                li < typedWord.length &&
                                li < targetWord.length &&
                                typedWord[li] === targetWord[li];
                            letter.className = `letter ${chOk ? 'letter-correct' : 'letter-incorrect'}`;
                        }
                    }
                }
            } else if (
                wordIndex === typedWords.length &&
                input.endsWith(' ') &&
                wordIndex < this.words.length
            ) {
                currentWordIndex = wordIndex;
            }
        }

        this.updateBasicStats(input, typedWords);

        if (currentWordIndex >= 0) {
            this.scrollToCurrentWord(currentWordIndex);
        }
    }

    // ------------------------------------------------------------------
    // Live stats (client-only, using standard WPM = correct_chars/5/min)
    // ------------------------------------------------------------------

    updateBasicStats(input, typedWords) {
        if (!this.startTime) return;

        const elapsed = (Date.now() - this.startTime) / 1000;
        const currentSecond = Math.floor(elapsed);

        if (currentSecond > this.lastSecond && currentSecond > 0) {
            this.captureSecondStats(currentSecond, input, elapsed);
            this.lastSecond = currentSecond;
        }

        this.detectErrors(input, elapsed);

        let completedWords = typedWords.length;
        if (!input.endsWith(' ') && typedWords.length > 0) completedWords--;

        let correctWords = 0;
        let correctChars = 0;
        for (let i = 0; i < completedWords && i < this.words.length; i++) {
            if (typedWords[i] === this.words[i]) {
                correctWords++;
                correctChars += this.words[i].length;
                if (i < this.words.length - 1) correctChars += 1;
            }
        }

        const accuracy = completedWords > 0 ? Math.round((correctWords / completedWords) * 100) : 100;
        const minutes = elapsed / 60;
        const wpm = minutes > 0 ? Math.round((correctChars / 5) / minutes) : 0;
        const cpm = minutes > 0 ? Math.round(correctChars / minutes) : 0;

        if (this.liveTimeEl) this.liveTimeEl.textContent = `${elapsed.toFixed(1)}s`;
        if (this.liveCPMEl) this.liveCPMEl.textContent = cpm;
        if (this.liveWPMEl) this.liveWPMEl.textContent = wpm;
        if (this.liveAccuracyEl) this.liveAccuracyEl.textContent = `${accuracy}%`;
        if (this.wordsProgressEl) this.wordsProgressEl.textContent = `${correctWords}/${this.words.length}`;

        if (this.progressBarEl) {
            const pct = (correctWords / this.words.length) * 100;
            this.progressBarEl.style.width = `${pct}%`;
        }
    }

    calculateCorrectCharacters(input) {
        const typedWords = input.trim().length > 0 ? input.trim().split(/\s+/) : [];
        let completedWords = typedWords.length;
        if (!input.endsWith(' ') && typedWords.length > 0) {
            completedWords -= 1;
        }

        let correctChars = 0;
        for (let i = 0; i < completedWords && i < this.words.length; i++) {
            if (typedWords[i] === this.words[i]) {
                correctChars += this.words[i].length;
                if (i < this.words.length - 1) correctChars += 1;
            }
        }
        return correctChars;
    }

    captureSecondStats(second, input, elapsed) {
        let totalCharsThisSecond = 0;
        let correctCharsThisSecond = 0;

        if (this.statsHistory.length > 0) {
            const prev = this.statsHistory[this.statsHistory.length - 1];
            totalCharsThisSecond = input.length - prev.totalChars;
            correctCharsThisSecond = this.calculateCorrectCharacters(input) - prev.correctChars;
        } else {
            totalCharsThisSecond = input.length;
            correctCharsThisSecond = this.calculateCorrectCharacters(input);
        }

        const instantaneousWPM = Math.max(0, Math.round((totalCharsThisSecond * 60) / 5));
        const totalCorrectChars = this.calculateCorrectCharacters(input);
        const cumulativeWPM = elapsed > 0 ? Math.round((totalCorrectChars / 5) * (60 / elapsed)) : 0;

        this.statsHistory.push({
            second,
            instantaneousWPM,
            cumulativeWPM: Math.max(0, cumulativeWPM),
            totalChars: input.length,
            correctChars: totalCorrectChars,
            charsThisSecond: totalCharsThisSecond,
        });
    }

    // ------------------------------------------------------------------
    // Error detection
    // ------------------------------------------------------------------

    detectErrors(input, elapsed, allCompleted = false) {
        const typedWords = this.getTypedWordsForErrorTracking(input);
        const existingErrors = new Map(this.errorHistory.map((e) => [e.key, e]));
        const nextErrors = [];

        const isInputComplete = allCompleted || input.endsWith(' ');
        const currentWordIdx = isInputComplete ? -1 : typedWords.length - 1;

        for (let wordIndex = 0; wordIndex < typedWords.length; wordIndex++) {
            const typedWord = typedWords[wordIndex] || '';
            const targetWord = this.words[wordIndex] || '';
            const isCurrentWord = wordIndex === currentWordIdx;

            // For the word still being typed, only check characters entered so far.
            // For completed (locked) words, check the full extent of both typed and
            // target to catch missing characters at the end and extra characters.
            const checkLength = isCurrentWord
                ? typedWord.length
                : Math.max(typedWord.length, targetWord.length);

            for (let charIndex = 0; charIndex < checkLength; charIndex++) {
                const typedChar = charIndex < typedWord.length ? typedWord[charIndex] : '⌀';
                const expectedChar = charIndex < targetWord.length ? targetWord[charIndex] : '∅';

                if (typedChar !== expectedChar) {
                    const key = `${wordIndex}:${charIndex}`;
                    const previous = existingErrors.get(key);

                    if (previous) {
                        nextErrors.push({
                            ...previous,
                            typedChar,
                            expectedChar,
                        });
                    } else {
                        nextErrors.push({
                            key,
                            wordIndex,
                            charIndex,
                            position: -1,
                            timestamp: elapsed,
                            second: Math.floor(elapsed),
                            typedChar,
                            expectedChar,
                        });
                    }
                }
            }
        }

        this.errorHistory = nextErrors;
        this.lastInputLength = input.length;
    }

    getTypedWordsForErrorTracking(input) {
        if (!input) return [];
        if (input.endsWith(' ')) {
            return input.trim().length > 0 ? input.trim().split(' ') : [];
        }
        return input.split(' ');
    }

    // ------------------------------------------------------------------
    // Scrolling (instant to avoid jitter during fast typing)
    // ------------------------------------------------------------------

    scrollToCurrentWord(index) {
        const el = this.wordElements[index];
        if (!el || !this.wordDisplay) return;

        const container = this.wordDisplay;
        const cRect = container.getBoundingClientRect();
        const wRect = el.getBoundingClientRect();
        const offset = wRect.top - cRect.top + wRect.height / 2 - cRect.height / 2;

        if (Math.abs(offset) > 30) {
            container.scrollTop += offset;
        }
    }

    // ------------------------------------------------------------------
    // Test lifecycle
    // ------------------------------------------------------------------

    startTest() {
        this.testStarted = true;
        this.startTime = Date.now();
        this.showLiveStats();
        this.startStatsUpdate();

        fetch('/start_test', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            credentials: 'same-origin',
        }).catch((err) => console.error('Error notifying server of test start:', err));
    }

    showLiveStats() {
        if (this.liveStats) this.liveStats.style.display = 'block';
    }

    startStatsUpdate() {
        this.updateInterval = setInterval(() => {
            if (this.testStarted && !this.testCompleted && this.startTime) {
                const elapsed = ((Date.now() - this.startTime) / 1000).toFixed(1);
                if (this.liveTimeEl) this.liveTimeEl.textContent = `${elapsed}s`;
            }
        }, 100);
    }

    // ------------------------------------------------------------------
    // Completion detection (client-side only)
    // ------------------------------------------------------------------

    /**
     * Word tokens like Python str.split(): any whitespace runs, no empty strings.
     */
    splitTypedWords(input) {
        const m = input.trim().match(/\S+/g);
        return m || [];
    }

    checkForCompletion(input) {
        if (this.testCompleted || this._submitting) return true;

        const typedWords = this.splitTypedWords(input);

        // Finish once the user has reached the final word and it matches the target.
        // Earlier words may have typos; accuracy is still computed on submit.
        if (typedWords.length === this.words.length && this.words.length > 0) {
            const lastTyped = typedWords[typedWords.length - 1];
            const lastTarget = this.words[this.words.length - 1];
            if (lastTyped === lastTarget) {
                this.finalizeErrors(input);
                this.submitTest(input.trim());
                return true;
            }
        }

        if (input.trim() === this.phrase) {
            this.finalizeErrors(input);
            this.submitTest(input.trim());
            return true;
        }

        return false;
    }

    finalizeErrors(input) {
        const elapsed = this.startTime ? (Date.now() - this.startTime) / 1000 : 0;
        this.detectErrors(input, elapsed, true);
    }

    async submitTest(typedText) {
        if (this.testCompleted || this._submitting) return;
        this._submitting = true;

        try {
            // Avoid 0s elapsed: server rejects when start_time is not set yet (race with /start_test)
            // and client_elapsed must be > 0.
            const rawElapsed = this.startTime != null ? (Date.now() - this.startTime) / 1000 : 0;
            const elapsed = Math.max(rawElapsed, 0.001);
            const response = await fetch('/submit_test', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                credentials: 'same-origin',
                body: JSON.stringify({ typed_text: typedText, elapsed_time: elapsed }),
            });
            const data = await response.json();

            if (data.status === 'completed') {
                this.completeTest(data.result);
            } else if (data.error) {
                console.error('Submit error:', data.error);
            }
        } catch (error) {
            console.error('Error submitting test:', error);
        } finally {
            this._submitting = false;
        }
    }

    completeTest(result) {
        this.testCompleted = true;
        this.testStarted = false;

        if (this.updateInterval) clearInterval(this.updateInterval);
        if (this.typingInput) this.typingInput.disabled = true;

        const detailedStats = {
            result,
            statsHistory: this.statsHistory,
            errorHistory: this.errorHistory,
            totalTime: result.time,
            phrase: this.phrase,
        };
        sessionStorage.setItem('testResults', JSON.stringify(detailedStats));

        if (this.onComplete) {
            this.onComplete(result, detailedStats);
        } else {
            window.location.href = '/test_results';
        }
    }

    // ------------------------------------------------------------------
    // Reset
    // ------------------------------------------------------------------

    resetWithNewData(phrase, words) {
        this.phrase = phrase;
        this.words = words;
        this.reset();
    }

    reset() {
        this.testStarted = false;
        this.testCompleted = false;
        this._submitting = false;
        this.currentInput = '';
        this.startTime = null;
        this.statsHistory = [];
        this.errorHistory = [];
        this.lastSecond = 0;
        this.lastInputLength = 0;

        if (this.updateInterval) clearInterval(this.updateInterval);

        if (this.typingInput) {
            this.typingInput.value = '';
            this.typingInput.disabled = false;
            this.typingInput.focus();
        }

        if (this.liveStats) this.liveStats.style.display = 'none';

        for (const element of this.wordElements) {
            element.className = 'word';
            for (const letter of element.querySelectorAll('.letter')) {
                letter.className = 'letter letter-pending';
            }
        }

        if (this.progressBarEl) this.progressBarEl.style.width = '0%';
        if (this.wordsProgressEl) this.wordsProgressEl.textContent = `0/${this.words.length}`;
    }
}

// ==========================================================================
// Global helper – rebuild the word display DOM
// ==========================================================================

function updateWordDisplayHTML(words) {
    const display = document.getElementById('wordDisplay');
    if (!display) return;

    display.innerHTML = words
        .map(
            (word, wi) =>
                `<span class="word" data-word-index="${wi}">${word
                    .split('')
                    .map(
                        (ch, ci) =>
                            `<span class="letter letter-pending" data-letter-index="${ci}">${ch}</span>`
                    )
                    .join('')}</span>`
        )
        .join(' ');

    if (window.typingTest) {
        window.typingTest.cacheWordElements();
    }
}

// ==========================================================================
// Global – start a new test (inline reset, no page reload)
// ==========================================================================

async function startNewTest() {
    const sel = document.getElementById('testType');
    const testType = sel ? sel.value : 'regular';

    try {
        const res = await fetch(`/new_test?test_type=${testType}`, { credentials: 'same-origin' });
        const data = await res.json();

        if (data.status === 'success') {
            window.typingTestData = {
                phrase: data.phrase,
                words: data.words,
                testType: data.test_type || testType,
            };

            updateWordDisplayHTML(data.words);

            if (window.typingTest) {
                window.typingTest.resetWithNewData(data.phrase, data.words);
            }
        }
    } catch (error) {
        console.error('Error starting new test:', error);
    }
}

function changeTestType() {
    const sel = document.getElementById('testType');
    const testType = sel ? sel.value : 'regular';
    window.location.href = `/?test_type=${testType}`;
}

// ==========================================================================
// Initialise on DOM ready
// ==========================================================================

document.addEventListener('DOMContentLoaded', function () {
    if (document.getElementById('typingInput')) {
        window.typingTest = new TypingTest(window.typingTestOptions || {});
    }
});

// Prevent context menu on the typing area
document.addEventListener('contextmenu', function (e) {
    if (e.target.closest('.word-display') || e.target.closest('.typing-input-container')) {
        e.preventDefault();
    }
});
