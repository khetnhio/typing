document.addEventListener('DOMContentLoaded', function() {
    // Get test results from sessionStorage
    const testResultsData = sessionStorage.getItem('testResults');
    
    if (!testResultsData) {
        // No test results found, redirect to home
        showError('No test results found. Please take a test first.');
        setTimeout(() => {
            window.location.href = '/';
        }, 3000);
        return;
    }
    
    try {
        const data = JSON.parse(testResultsData);
        displayResults(data);
    } catch (error) {
        console.error('Error parsing test results:', error);
        showError('Error loading test results. Please try again.');
        setTimeout(() => {
            window.location.href = '/';
        }, 3000);
    }
});

function displayResults(data) {
    const { result, statsHistory, errorHistory, totalTime, phrase } = data;
    
    // Store data globally for debug access
    window.testResultsData = data;
    
    // Display overall statistics
    displayOverallStats(result);
    
    // Create the typing speed chart
    createSpeedChart(statsHistory, errorHistory, totalTime);
    
    // Display error analysis
    displayErrorAnalysis(errorHistory, phrase);
    
    // Display detailed statistics
    displayDetailedStats(result, statsHistory, errorHistory);
}

function resultsChartPalette() {
    const r = document.documentElement;
    const s = getComputedStyle(r);
    const pick = (name, fallback) => {
        const v = s.getPropertyValue(name).trim();
        return v || fallback;
    };
    return {
        text: pick('--text-color', '#323437'),
        grid: pick('--border-color', '#c6c6c8'),
        instant: pick('--chart-instant', '#8fa4c8'),
        instantFill: pick('--chart-instant-fill', 'rgba(143, 164, 200, 0.14)'),
        cumulative: pick('--chart-cumulative', '#92b8a6'),
        cumulativeFill: pick('--chart-cumulative-fill', 'rgba(146, 184, 166, 0.14)'),
        error: pick('--chart-error', '#c99494'),
    };
}

function displayOverallStats(result) {
    const overallStats = document.getElementById('overallStats');
    
    overallStats.innerHTML = `
        <div class="col-6 col-md-3">
            <div class="stat-card">
                <div class="stat-value text-primary">${result.wpm}</div>
                <div class="stat-label">Words per Minute</div>
            </div>
        </div>
        <div class="col-6 col-md-3">
            <div class="stat-card">
                <div class="stat-value text-success">${result.accuracy}%</div>
                <div class="stat-label">Accuracy</div>
            </div>
        </div>
        <div class="col-6 col-md-3">
            <div class="stat-card">
                <div class="stat-value text-info">${result.time}s</div>
                <div class="stat-label">Total Time</div>
            </div>
        </div>
        <div class="col-6 col-md-3">
            <div class="stat-card">
                <div class="stat-value text-warning">${result.correct_words}/${result.total_words}</div>
                <div class="stat-label">Correct Words</div>
            </div>
        </div>
    `;
}

function createSpeedChart(statsHistory, errorHistory, totalTime) {
    const ctx = document.getElementById('speedChart').getContext('2d');
    
    // Prepare data for the chart
    const labels = [];
    const instantaneousWPM = [];
    const cumulativeWPM = [];
    const errorPoints = [];
    
    // Create labels and data points for each second
    const maxSeconds = Math.ceil(totalTime);
    for (let i = 1; i <= maxSeconds; i++) {
        labels.push(i);
        
        // Find stats for this second
        const stat = statsHistory.find(s => s.second === i);
        if (stat) {
            instantaneousWPM.push(stat.instantaneousWPM);
            cumulativeWPM.push(stat.cumulativeWPM);
        } else {
            // If no data for this second, use previous value or 0
            instantaneousWPM.push(instantaneousWPM[instantaneousWPM.length - 1] || 0);
            cumulativeWPM.push(cumulativeWPM[cumulativeWPM.length - 1] || 0);
        }
        
        // Check for errors in this second
        const errorsInSecond = errorHistory.filter(e => e.second === i);
        if (errorsInSecond.length > 0) {
            // Use the WPM at the time of the first error in this second
            const errorWPM = stat ? stat.cumulativeWPM : (cumulativeWPM[cumulativeWPM.length - 1] || 0);
            errorPoints.push({ x: i, y: errorWPM });
        }
    }
    
    const pal = resultsChartPalette();
    const chart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Instantaneous WPM (Raw Speed)',
                    data: instantaneousWPM,
                    borderColor: pal.instant,
                    backgroundColor: pal.instantFill,
                    borderWidth: 2,
                    fill: false,
                    tension: 0.4
                },
                {
                    label: 'Cumulative WPM (Corrected)',
                    data: cumulativeWPM,
                    borderColor: pal.cumulative,
                    backgroundColor: pal.cumulativeFill,
                    borderWidth: 2,
                    fill: false,
                    tension: 0.4
                },
                {
                    label: 'Errors',
                    data: errorPoints,
                    backgroundColor: pal.error,
                    borderColor: pal.error,
                    pointRadius: 6,
                    pointHoverRadius: 8,
                    showLine: false,
                    pointStyle: 'circle'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Time (seconds)',
                        color: pal.text,
                    },
                    ticks: { color: pal.text },
                    grid: { color: pal.grid },
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Words per Minute',
                        color: pal.text,
                    },
                    ticks: { color: pal.text },
                    grid: { color: pal.grid },
                    beginAtZero: true
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                    labels: { color: pal.text },
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    callbacks: {
                        title: function(context) {
                            return `Second ${context[0].label}`;
                        },
                        label: function(context) {
                            if (context.dataset.label === 'Errors') {
                                const errorCount = errorHistory.filter(e => e.second === context.parsed.x).length;
                                return `${errorCount} error(s) at ${context.parsed.y} WPM`;
                            }
                            return `${context.dataset.label}: ${context.parsed.y} WPM`;
                        }
                    }
                }
            },
            interaction: {
                mode: 'nearest',
                axis: 'x',
                intersect: false
            }
        }
    });
}

function displayErrorAnalysis(errorHistory, phrase) {
    const errorContent = document.getElementById('errorContent');
    
    if (errorHistory.length === 0) {
        errorContent.innerHTML = `
            <div class="alert alert-success">
                <i class="fas fa-check-circle"></i> Excellent! No errors detected during this test.
            </div>
        `;
        return;
    }
    
    // Group errors by character
    const errorsByChar = {};
    errorHistory.forEach(error => {
        const char = error.expectedChar;
        if (!errorsByChar[char]) {
            errorsByChar[char] = [];
        }
        errorsByChar[char].push(error);
    });
    
    let errorAnalysisHTML = `
        <div class="alert alert-warning">
            <i class="fas fa-exclamation-triangle"></i> 
            <strong>${errorHistory.length}</strong> error(s) detected during this test.
        </div>
        <h6>Most Common Error Characters:</h6>
        <div class="row">
    `;
    
    // Sort characters by error frequency
    const sortedErrors = Object.entries(errorsByChar)
        .sort(([,a], [,b]) => b.length - a.length)
        .slice(0, 5); // Show top 5
    
    sortedErrors.forEach(([char, errors]) => {
        const displayChar = char === ' ' ? 'Space' : char;
        errorAnalysisHTML += `
            <div class="col-md-6 col-lg-4 mb-2">
                <div class="border p-2 rounded">
                    <strong>'${displayChar}'</strong>: ${errors.length} error(s)
                </div>
            </div>
        `;
    });
    
    errorAnalysisHTML += `
        </div>
        <h6 class="mt-3">Error Timeline:</h6>
        <div class="timeline">
    `;
    
    // Show chronological errors
    errorHistory.slice(0, 10).forEach(error => { // Show first 10 errors
        const displayChar = error.expectedChar === ' ' ? 'Space' : error.expectedChar;
        const typedChar = error.typedChar === ' ' ? 'Space' : error.typedChar;
        errorAnalysisHTML += `
            <div class="timeline-item mb-2">
                <small class="text-muted">${error.timestamp.toFixed(1)}s:</small>
                Expected '<strong>${displayChar}</strong>' but typed '<strong class="text-danger">${typedChar}</strong>'
            </div>
        `;
    });
    
    if (errorHistory.length > 10) {
        errorAnalysisHTML += `<small class="text-muted">... and ${errorHistory.length - 10} more error(s)</small>`;
    }
    
    errorAnalysisHTML += '</div>';
    errorContent.innerHTML = errorAnalysisHTML;
}

function displayDetailedStats(result, statsHistory, errorHistory) {
    const detailedStats = document.getElementById('detailedStats');
    
    // Calculate additional statistics
    const avgInstantaneousWPM = statsHistory.length > 0 ? 
        Math.round(statsHistory.reduce((sum, stat) => sum + stat.instantaneousWPM, 0) / statsHistory.length) : 0;
    
    const maxInstantaneousWPM = statsHistory.length > 0 ? 
        Math.max(...statsHistory.map(stat => stat.instantaneousWPM)) : 0;
    
    const consistency = statsHistory.length > 1 ? 
        calculateConsistency(statsHistory.map(stat => stat.instantaneousWPM)) : 100;
    
    // Calculate error rate as percentage of total characters attempted
    const totalCharsAttempted = statsHistory.length > 0 ? 
        Math.max(...statsHistory.map(stat => stat.totalChars)) : 
        (result.typed_text ? result.typed_text.length : 0);
    
    const errorRate = totalCharsAttempted > 0 ? 
        ((errorHistory.length / totalCharsAttempted) * 100).toFixed(1) : 0;
    
    detailedStats.innerHTML = `
        <div class="col-md-6 col-lg-3 mb-3">
            <div class="border p-3 rounded text-center">
                <h6 class="text-muted">Average Instant WPM</h6>
                <div class="h4 text-primary">${avgInstantaneousWPM}</div>
            </div>
        </div>
        <div class="col-md-6 col-lg-3 mb-3">
            <div class="border p-3 rounded text-center">
                <h6 class="text-muted">Peak WPM</h6>
                <div class="h4 text-success">${maxInstantaneousWPM}</div>
            </div>
        </div>
        <div class="col-md-6 col-lg-3 mb-3">
            <div class="border p-3 rounded text-center">
                <h6 class="text-muted">Consistency</h6>
                <div class="h4 text-info">${consistency}%</div>
            </div>
        </div>
        <div class="col-md-6 col-lg-3 mb-3">
            <div class="border p-3 rounded text-center">
                <h6 class="text-muted">Error Rate</h6>
                <div class="h4 text-warning">${errorRate}%</div>
            </div>
        </div>
        <div class="col-12 mt-3">
            <div class="border p-3 rounded">
                <h6 class="text-muted">Test Information</h6>
                <ul class="list-unstyled mb-0">
                    <li><strong>Characters typed:</strong> ${result.typed_text ? result.typed_text.length : 0}</li>
                    <li><strong>Phrase length:</strong> ${result.phrase_length}</li>
                    <li><strong>Test date:</strong> ${result.date}</li>
                    <li><strong>Data points collected:</strong> ${statsHistory.length}</li>
                </ul>
            </div>
        </div>
    `;
}

function calculateConsistency(wpmValues) {
    if (wpmValues.length < 2) return 100;
    
    const mean = wpmValues.reduce((sum, val) => sum + val, 0) / wpmValues.length;
    const variance = wpmValues.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / wpmValues.length;
    const standardDeviation = Math.sqrt(variance);
    
    // Calculate consistency as inverse of coefficient of variation
    const coefficientOfVariation = mean > 0 ? (standardDeviation / mean) : 0;
    const consistency = Math.max(0, Math.min(100, 100 - (coefficientOfVariation * 100)));
    
    return Math.round(consistency);
}

function showError(message) {
    const container = document.querySelector('.container');
    container.innerHTML = `
        <div class="alert alert-danger text-center">
            <i class="fas fa-exclamation-triangle"></i>
            <h4>Error</h4>
            <p>${message}</p>
            <a href="/" class="btn btn-primary">Go to Home</a>
        </div>
    `;
}

function toggleDebugInfo() {
    const debugCard = document.getElementById('debugCard');
    const debugContent = document.getElementById('debugContent');
    
    if (debugCard.style.display === 'none') {
        // Show debug info
        debugCard.style.display = 'block';
        
        if (window.testResultsData) {
            const data = window.testResultsData;
            const { result, statsHistory, errorHistory, totalTime, phrase } = data;
            
            let debugHTML = `
                <h6>Raw Test Data:</h6>
                <div class="row">
                    <div class="col-md-6">
                        <h6 class="text-primary">Test Result:</h6>
                        <pre style="font-size: 0.8em; max-height: 200px; overflow: auto;">${JSON.stringify(result, null, 2)}</pre>
                    </div>
                    <div class="col-md-6">
                        <h6 class="text-success">Error History (${errorHistory.length} errors):</h6>
                        <pre style="font-size: 0.8em; max-height: 200px; overflow: auto;">${JSON.stringify(errorHistory.slice(0, 10), null, 2)}</pre>
                        ${errorHistory.length > 10 ? `<small class="text-muted">... and ${errorHistory.length - 10} more</small>` : ''}
                    </div>
                </div>
                
                <h6 class="mt-3 text-info">Stats History Sample (${statsHistory.length} data points):</h6>
                <pre style="font-size: 0.8em; max-height: 200px; overflow: auto;">${JSON.stringify(statsHistory.slice(0, 5), null, 2)}</pre>
                ${statsHistory.length > 5 ? `<small class="text-muted">... and ${statsHistory.length - 5} more data points</small>` : ''}
                
                <h6 class="mt-3 text-warning">Analysis:</h6>
                <ul class="list-unstyled">
                    <li><strong>Target phrase:</strong> "${phrase}" (${phrase.length} chars)</li>
                    <li><strong>Total test time:</strong> ${totalTime.toFixed(2)}s</li>
                    <li><strong>Error rate:</strong> ${((errorHistory.length / phrase.length) * 100).toFixed(2)}%</li>
                    <li><strong>Data collection rate:</strong> ${(statsHistory.length / totalTime).toFixed(1)} samples/second</li>
                </ul>
                
                <div class="alert alert-info mt-3">
                    <strong>Troubleshooting Tips:</strong>
                    <ul class="mb-0">
                        <li>If error count seems high, check if errors were properly cleaned up after corrections</li>
                        <li>If stats seem inconsistent, compare live tracking vs final results</li>
                        <li>Error timeline should match your actual typing mistakes</li>
                        <li>WPM spikes indicate calculation issues or very fast/slow moments</li>
                    </ul>
                </div>
            `;
            
            debugContent.innerHTML = debugHTML;
        } else {
            debugContent.innerHTML = '<p class="text-muted">No test data available for debugging.</p>';
        }
    } else {
        // Hide debug info
        debugCard.style.display = 'none';
    }
} 