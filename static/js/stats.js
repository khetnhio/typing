// Statistics page functionality
document.addEventListener('DOMContentLoaded', function() {
    if (window.statsData && window.statsData.length > 0) {
        calculateSummaryStats();
        createPerformanceChart();
    }
});

function calculateSummaryStats() {
    const data = window.statsData;
    
    if (!data || data.length === 0) return;
    
    // Calculate best WPM
    const bestWPM = Math.max(...data.map(test => test.wpm || (test.cpm / 5)));
    document.getElementById('bestWPM').textContent = Math.round(bestWPM);
    
    // Calculate average accuracy
    const avgAccuracy = data.reduce((sum, test) => sum + test.accuracy, 0) / data.length;
    document.getElementById('avgAccuracy').textContent = `${Math.round(avgAccuracy)}%`;
    
    // Calculate average CPM
    const avgCPM = data.reduce((sum, test) => sum + test.cpm, 0) / data.length;
    document.getElementById('avgCPM').textContent = Math.round(avgCPM);
}

function chartPalette() {
    const r = document.documentElement;
    const s = getComputedStyle(r);
    const pick = (name, fallback) => {
        const v = s.getPropertyValue(name).trim();
        return v || fallback;
    };
    return {
        text: pick('--text-color', '#323437'),
        grid: pick('--border-color', '#c6c6c8'),
        wpm: pick('--chart-wpm', '#92b8a6'),
        wpmFill: pick('--chart-wpm-fill', 'rgba(146, 184, 166, 0.16)'),
        acc: pick('--chart-acc', '#8fa4c8'),
        accFill: pick('--chart-acc-fill', 'rgba(143, 164, 200, 0.16)'),
    };
}

function createPerformanceChart() {
    const data = window.statsData;
    
    if (!data || data.length === 0) return;
    
    const ctx = document.getElementById('performanceChart').getContext('2d');
    const palette = chartPalette();
    
    // Prepare data for chart (last 20 tests)
    const chartData = data.slice(-20);
    const labels = chartData.map((_, index) => `Test ${index + 1}`);
    const wpmData = chartData.map(test => test.wpm || (test.cpm / 5));
    const accuracyData = chartData.map(test => test.accuracy);
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'WPM',
                    data: wpmData,
                    borderColor: palette.wpm,
                    backgroundColor: palette.wpmFill,
                    tension: 0.4,
                    yAxisID: 'y'
                },
                {
                    label: 'Accuracy (%)',
                    data: accuracyData,
                    borderColor: palette.acc,
                    backgroundColor: palette.accFill,
                    tension: 0.4,
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            plugins: {
                legend: {
                    position: 'top',
                    labels: { color: palette.text },
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    callbacks: {
                        afterLabel: function(context) {
                            if (context.datasetIndex === 0) {
                                const testIndex = context.dataIndex;
                                const test = chartData[testIndex];
                                return `CPM: ${test.cpm} | Time: ${test.time}s`;
                            }
                            return '';
                        }
                    }
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Recent Tests',
                        color: palette.text,
                    },
                    ticks: { color: palette.text },
                    grid: { color: palette.grid },
                },
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    title: {
                        display: true,
                        text: 'Words Per Minute (WPM)',
                        color: palette.wpm,
                    },
                    ticks: {
                        color: palette.wpm,
                    },
                    grid: { color: palette.grid },
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    title: {
                        display: true,
                        text: 'Accuracy (%)',
                        color: palette.acc,
                    },
                    ticks: {
                        color: palette.acc,
                    },
                    grid: {
                        drawOnChartArea: false,
                    },
                    min: 0,
                    max: 100
                }
            }
        }
    });
}

async function clearHistory() {
    if (confirm('Are you sure you want to clear all typing test history? This action cannot be undone.')) {
        try {
            const response = await fetch('/api/clear_history', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            if (response.ok) {
                location.reload();
            } else {
                alert('Failed to clear history. Please try again.');
            }
        } catch (error) {
            console.error('Error clearing history:', error);
            alert('An error occurred while clearing history.');
        }
    }
}

// Export functionality
function exportStats() {
    const data = window.statsData;
    
    if (!data || data.length === 0) {
        alert('No data to export');
        return;
    }
    
    // Convert to CSV
    const headers = ['Date', 'Time (s)', 'CPM', 'WPM', 'Accuracy (%)', 'Correct Words', 'Total Words', 'Phrase Length'];
    const csvContent = [
        headers.join(','),
        ...data.map(test => [
            test.date,
            test.time,
            test.cpm,
            test.wpm || Math.round(test.cpm / 5),
            test.accuracy,
            test.correct_words,
            test.total_words,
            test.phrase_length
        ].join(','))
    ].join('\n');
    
    // Download CSV
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'typing_test_stats.csv';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

// Add export button if we have data
if (window.statsData && window.statsData.length > 0) {
    document.addEventListener('DOMContentLoaded', function() {
        const clearButton = document.querySelector('button[onclick="clearHistory()"]');
        if (clearButton) {
            const exportButton = document.createElement('button');
            exportButton.className = 'btn btn-sm btn-outline-primary me-2';
            exportButton.innerHTML = '<i class="fas fa-download"></i> Export CSV';
            exportButton.onclick = exportStats;
            clearButton.parentNode.insertBefore(exportButton, clearButton);
        }
    });
} 