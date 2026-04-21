/*
Student Performance Prediction System - JavaScript
Frontend interactivity and API communication
*/

// Utility Functions
const API = {
    uploadCSV: '/api/upload-csv',
    trainModel: '/api/train-model',
    predict: '/api/predict',
    stats: '/api/stats',
    trainingStats: '/api/training-stats',
    predictions: '/api/predictions',
    downloadReport: '/api/download-report',
    clearData: '/api/clear-data'
};

// Show alert messages
function showAlert(message, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <i class="fas fa-${type === 'success' ? 'check-circle' : type === 'danger' ? 'exclamation-circle' : 'info-circle'}"></i>
        <span>${message}</span>
    `;

    const container = document.querySelector('.main-content') || document.body;
    container.insertBefore(alertDiv, container.firstChild);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        alertDiv.style.opacity = '0';
        setTimeout(() => alertDiv.remove(), 300);
    }, 5000);
}

// Show loading spinner
function showLoading(element, show = true) {
    if (show) {
        element.innerHTML = `
            <div class="spinner-container">
                <div class="spinner"></div>
                <span class="loading-text">Processing...</span>
            </div>
        `;
    }
}

// Reset form fields
function resetForm(formId) {
    const form = document.getElementById(formId);
    if (form) form.reset();
}

// Format percentage
function formatPercentage(value) {
    return (parseFloat(value) * 100).toFixed(2) + '%';
}

// ==================== CSV UPLOAD HANDLER ====================

function handleCSVUpload(event) {
    const form = document.getElementById('csvUploadForm');
    const fileInput = document.getElementById('csvFile');
    const uploadBtn = document.getElementById('uploadBtn');
    const statsDiv = document.getElementById('uploadStats');

    if (!fileInput.files.length) {
        showAlert('Please select a CSV file', 'warning');
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    uploadBtn.disabled = true;
    showLoading(statsDiv);

    fetch(API.uploadCSV, {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showAlert(data.message, 'success');
                resetForm('csvUploadForm');

                // Display stats
                const stats = data.stats;
                statsDiv.innerHTML = `
                <div class="row">
                    <div class="col-md-6">
                        <h5>Dataset Statistics</h5>
                        <ul class="list-unstyled">
                            <li><strong>Total Students:</strong> ${stats.total_students}</li>
                            <li><strong>Avg Previous Score:</strong> ${stats.averages.avg_previous?.toFixed(2) || 'N/A'}</li>
                            <li><strong>Avg Final Score:</strong> ${stats.averages.avg_final?.toFixed(2) || 'N/A'}</li>
                            <li><strong>Avg Attendance:</strong> ${stats.averages.avg_attendance?.toFixed(2) || 'N/A'}%</li>
                        </ul>
                    </div>
                    <div class="col-md-6">
                        <h5>Pass/Fail Distribution</h5>
                        <ul class="list-unstyled">
                            ${Object.entries(stats.pass_fail_distribution).map(([status, count]) =>
                    `<li><strong>${status}:</strong> ${count} students</li>`
                ).join('')}
                        </ul>
                    </div>
                </div>
            `;
            } else {
                showAlert(data.message, 'danger');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Error uploading file', 'danger');
        })
        .finally(() => {
            uploadBtn.disabled = false;
        });
}

// ==================== MODEL TRAINING HANDLER ====================

function trainModel() {
    const trainBtn = document.getElementById('trainBtn');
    const resultsDiv = document.getElementById('trainingResults');

    trainBtn.disabled = true;
    showLoading(resultsDiv);

    fetch(API.trainModel, {
        method: 'POST'
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showAlert('Model trained successfully!', 'success');

                const stats = data.training_stats;
                const withinTargetBand = data.within_target_band;
                const possibleOverfitting = data.possible_overfitting;

                resultsDiv.innerHTML = `
                <div class="row">
                    <div class="col-md-6">
                        <div class="card">
                            <div class="card-header">
                                <i class="fas fa-chart-bar"></i> Model Performance
                            </div>
                            <div class="card-body">
                                <div class="stat-metric">
                                    <label>Accuracy</label>
                                    <div class="metric-value ${withinTargetBand ? 'text-success' : possibleOverfitting ? 'text-warning' : 'text-danger'}">
                                        ${(stats.accuracy * 100).toFixed(2)}%
                                    </div>
                                    ${withinTargetBand ?
                        '<p class="text-success"><i class="fas fa-check"></i> Within 80%-90% target band</p>' :
                        possibleOverfitting ?
                            '<p class="text-warning"><i class="fas fa-exclamation-triangle"></i> Above 90% (possible overfitting)</p>' :
                            '<p class="text-danger"><i class="fas fa-times"></i> Below 80% threshold</p>'
                    }
                                </div>
                                <div class="stat-metric">
                                    <label>Precision</label>
                                    <div class="metric-value">${(stats.precision * 100).toFixed(2)}%</div>
                                </div>
                                <div class="stat-metric">
                                    <label>Recall</label>
                                    <div class="metric-value">${(stats.recall * 100).toFixed(2)}%</div>
                                </div>
                                <div class="stat-metric">
                                    <label>Trained</label>
                                    <div class="metric-value">${stats.trained_date}</div>
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="card">
                            <div class="card-header">
                                <i class="fas fa-th"></i> Confusion Matrix
                            </div>
                            <div class="card-body">
                                <div style="overflow-x: auto;">
                                    <table class="confusion-matrix">
                                        <tr>
                                            <th colspan="2">Confusion Matrix</th>
                                        </tr>
                                        <tr>
                                            <th>Actual \ Predicted</th>
                                            <th>Fail (0)</th>
                                            <th>Pass (1)</th>
                                        </tr>
                                        <tr>
                                            <th>Fail (0)</th>
                                            <td class="tn">${stats.confusion_matrix[0][0]}</td>
                                            <td class="fp">${stats.confusion_matrix[0][1]}</td>
                                        </tr>
                                        <tr>
                                            <th>Pass (1)</th>
                                            <td class="fn">${stats.confusion_matrix[1][0]}</td>
                                            <td class="tp">${stats.confusion_matrix[1][1]}</td>
                                        </tr>
                                    </table>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            `;
            } else {
                showAlert(data.message, 'danger');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Error training model', 'danger');
        })
        .finally(() => {
            trainBtn.disabled = false;
        });
}

// ==================== PREDICTION HANDLER ====================

function makePrediction() {
    const form = document.getElementById('predictionForm');
    const predictBtn = document.getElementById('predictBtn');
    const resultDiv = document.getElementById('predictionResult');

    // Validate form
    if (!form.checkValidity()) {
        showAlert('Please fill all required fields', 'warning');
        return;
    }

    const formData = new FormData(form);
    const data = {
        student_name: formData.get('student_name'),
        gender: formData.get('gender'),
        age: formData.get('age'),
        study_hours_per_week: formData.get('study_hours_per_week'),
        attendance_rate: formData.get('attendance_rate'),
        parent_education: formData.get('parent_education'),
        internet_access: formData.get('internet_access'),
        extracurricular: formData.get('extracurricular'),
        previous_score: formData.get('previous_score')
    };

    predictBtn.disabled = true;
    showLoading(resultDiv);

    fetch(API.predict, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const isPassed = data.prediction.toLowerCase() === 'yes';

                resultDiv.innerHTML = `
                <div class="result-container ${isPassed ? 'result-pass' : 'result-fail'}">
                    <div class="result-icon">
                        ${isPassed ? '<i class="fas fa-check-circle"></i>' : '<i class="fas fa-times-circle"></i>'}
                    </div>
                    <div class="result-text">
                        Student will <strong>${isPassed ? 'PASS' : 'FAIL'}</strong>
                    </div>
                    <div class="result-confidence">
                        Confidence: <strong>${data.confidence}</strong>
                    </div>
                    <div class="result-details">
                        <div class="result-detail">
                            <div class="result-detail-label">Probability of Pass</div>
                            <div class="result-detail-value text-success">${data.probability_pass}</div>
                        </div>
                        <div class="result-detail">
                            <div class="result-detail-label">Probability of Fail</div>
                            <div class="result-detail-value text-danger">${data.probability_fail}</div>
                        </div>
                    </div>
                </div>
            `;

                showAlert('Prediction completed successfully!', 'success');

            } else {
                showAlert(data.message, 'danger');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Error making prediction', 'danger');
        })
        .finally(() => {
            predictBtn.disabled = false;
        });
}

// Reset prediction form
function resetPredictionForm() {
    resetForm('predictionForm');
    const resultDiv = document.getElementById('predictionResult');
    if (resultDiv) resultDiv.innerHTML = '';
}

// ==================== VISUALIZATION HANDLERS ====================

function loadDashboardCharts() {
    fetch(API.stats)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                drawPassFailChart(data.data.students.pass_fail_distribution);
            }
        })
        .catch(error => console.error('Error loading charts:', error));
}

function loadTrainingCharts() {
    fetch(API.trainingStats)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                drawAccuracyChart(data.training_stats);
                drawFeatureImportanceChart(data.feature_importance);

                // Draw confusion matrix
                const cm = data.training_stats.confusion_matrix;
                if (cm) {
                    const cmDiv = document.getElementById('confusionMatrixDiv');
                    if (cmDiv) {
                        cmDiv.innerHTML = `
                            <div style="overflow-x: auto;">
                                <table class="confusion-matrix">
                                    <tr>
                                        <th colspan="2">Confusion Matrix</th>
                                    </tr>
                                    <tr>
                                        <th>Actual \ Predicted</th>
                                        <th>Fail (0)</th>
                                        <th>Pass (1)</th>
                                    </tr>
                                    <tr>
                                        <th>Fail (0)</th>
                                        <td class="tn">${cm[0][0]}</td>
                                        <td class="fp">${cm[0][1]}</td>
                                    </tr>
                                    <tr>
                                        <th>Pass (1)</th>
                                        <td class="fn">${cm[1][0]}</td>
                                        <td class="tp">${cm[1][1]}</td>
                                    </tr>
                                </table>
                            </div>
                        `;
                    }
                }
            }
        })
        .catch(error => console.error('Error loading training charts:', error));
}

function drawPassFailChart(data) {
    const ctx = document.getElementById('passFailChart');
    if (!ctx) return;

    if (window.passFailChartInstance) {
        window.passFailChartInstance.destroy();
    }

    const labels = Object.keys(data);
    const values = Object.values(data);
    const colors = labels.map(l => l.toLowerCase() === 'yes' ? '#10b981' : '#ef4444');

    window.passFailChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: labels.map(l => l.toUpperCase()),
            datasets: [{
                data: values,
                backgroundColor: colors,
                borderColor: 'white',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        font: { size: 14, weight: 'bold' },
                        padding: 15
                    }
                }
            }
        }
    });
}

function drawAccuracyChart(stats) {
    const ctx = document.getElementById('accuracyChart');
    if (!ctx) return;

    if (window.accuracyChartInstance) {
        window.accuracyChartInstance.destroy();
    }

    window.accuracyChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Accuracy', 'Precision', 'Recall'],
            datasets: [{
                label: 'Score',
                data: [
                    stats.accuracy * 100,
                    stats.precision * 100,
                    stats.recall * 100
                ],
                backgroundColor: ['#6366f1', '#ec4899', '#10b981'],
                borderRadius: 8,
                borderSkipped: false
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function (context) {
                            return context.parsed.x.toFixed(2) + '%';
                        }
                    }
                }
            },
            scales: {
                x: {
                    max: 100,
                    ticks: {
                        callback: function (value) {
                            return value + '%';
                        }
                    }
                }
            }
        }
    });
}

function drawFeatureImportanceChart(features) {
    const ctx = document.getElementById('featureImportanceChart');
    if (!ctx || !features || features.length === 0) return;

    if (window.featureChartInstance) {
        window.featureChartInstance.destroy();
    }

    // Get top 8 features
    const topFeatures = features.slice(0, 8);
    const labels = topFeatures.map(f => f[0]);
    const values = topFeatures.map(f => f[1] * 100);

    window.featureChartInstance = new Chart(ctx, {
        type: 'horizontalBar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Importance (%)',
                data: values,
                backgroundColor: '#6366f1',
                borderRadius: 5,
                borderSkipped: false
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false },
                tooltip: {
                    callbacks: {
                        label: function (context) {
                            return context.parsed.x.toFixed(2) + '%';
                        }
                    }
                }
            },
            scales: {
                x: {
                    max: 100,
                    ticks: {
                        callback: function (value) {
                            return value + '%';
                        }
                    }
                }
            }
        }
    });
}

// ==================== PREDICTION HISTORY ====================

function loadPredictionHistory() {
    const tableBody = document.getElementById('predictionsTableBody');
    if (!tableBody) return;

    fetch(API.predictions)
        .then(response => response.json())
        .then(data => {
            if (data.success && data.data.length > 0) {
                tableBody.innerHTML = data.data.map(pred => `
                    <tr>
                        <td>${pred.student_name}</td>
                        <td>${pred.gender}</td>
                        <td>${pred.age}</td>
                        <td>${pred.study_hours_per_week}</td>
                        <td>${pred.attendance_rate}%</td>
                        <td>${pred.previous_score}</td>
                        <td><span class="badge badge-${pred.prediction.toLowerCase() === 'yes' ? 'success' : 'danger'}">${pred.prediction}</span></td>
                        <td>${pred.confidence?.toFixed(2) || 'N/A'}%</td>
                        <td>${new Date(pred.predicted_at).toLocaleDateString()}</td>
                    </tr>
                `).join('');
            } else {
                tableBody.innerHTML = '<tr><td colspan="9" class="text-center text-muted">No predictions yet</td></tr>';
            }
        })
        .catch(error => console.error('Error loading history:', error));
}

// Download report
function downloadReport() {
    const downloadBtn = document.getElementById('downloadBtn');
    downloadBtn.disabled = true;

    fetch(API.downloadReport)
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                // Create blob and download
                const blob = new Blob([data.csv_data], { type: 'text/csv' });
                const url = window.URL.createObjectURL(blob);
                const link = document.createElement('a');
                link.href = url;
                link.download = data.filename;
                link.click();
                window.URL.revokeObjectURL(url);

                showAlert('Report downloaded successfully', 'success');
            } else {
                showAlert(data.message, 'warning');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Error downloading report', 'danger');
        })
        .finally(() => {
            downloadBtn.disabled = false;
        });
}

// Clear all data
function clearAllData() {
    if (!confirm('Are you sure you want to clear all uploaded data and predictions? This action cannot be undone.')) {
        return;
    }

    const clearBtn = document.getElementById('clearBtn');
    clearBtn.disabled = true;

    fetch(API.clearData, {
        method: 'POST'
    })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                showAlert('All data cleared successfully', 'success');
                setTimeout(() => location.reload(), 1500);
            } else {
                showAlert(data.message, 'danger');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Error clearing data', 'danger');
        })
        .finally(() => {
            clearBtn.disabled = false;
        });
}

// ==================== PAGE INITIALIZATION ====================

document.addEventListener('DOMContentLoaded', function () {
    // Load charts on dashboard
    const passFailChart = document.getElementById('passFailChart');
    if (passFailChart) {
        loadDashboardCharts();
    }

    // Load charts on visualization page
    const accuracyChart = document.getElementById('accuracyChart');
    if (accuracyChart) {
        loadTrainingCharts();
    }

    // Load prediction history
    const predictionsTable = document.getElementById('predictionsTableBody');
    if (predictionsTable) {
        loadPredictionHistory();
    }
});
