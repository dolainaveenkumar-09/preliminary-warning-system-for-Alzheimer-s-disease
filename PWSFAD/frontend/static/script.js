// Alzheimer's Disease Detection - Frontend Script

const API_URL = 'http://localhost:5000/api';
let predictionHistory = [];

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    setupEventListeners();
    loadHistory();
});

// Setup event listeners
function setupEventListeners() {
    const form = document.getElementById('predictionForm');
    if (form) {
        form.addEventListener('submit', handlePrediction);
    }

    const exportBtn = document.getElementById('exportBtn');
    if (exportBtn) {
        exportBtn.addEventListener('click', exportHistory);
    }

    // Smooth scroll for navigation links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

// Handle prediction form submission
async function handlePrediction(e) {
    e.preventDefault();

    // Get form data
    const formData = new FormData(e.target);
    const data = {
        patient_name: formData.get('patient_name'),
        patient_id: formData.get('patient_id'),
        age: parseInt(formData.get('age')),
        mmse_score: parseInt(formData.get('mmse_score')),
        moca_score: parseInt(formData.get('moca_score')),
        faq_score: parseInt(formData.get('faq_score')),
        adl_score: parseInt(formData.get('adl_score')) || 0,
        iadl_score: parseInt(formData.get('iadl_score')) || 0,
        memory_complaints: parseInt(formData.get('memory_complaints')) || 0,
        hypertension: formData.get('hypertension') ? 1 : 0,
        diabetes: formData.get('diabetes') ? 1 : 0,
        heart_disease: formData.get('heart_disease') ? 1 : 0,
        stroke_history: formData.get('stroke_history') ? 1 : 0,
        depression: formData.get('depression') ? 1 : 0,
        family_history: formData.get('family_history') ? 1 : 0
    };

    try {
        // Show loading state
        const submitBtn = e.target.querySelector('button[type="submit"]');
        submitBtn.disabled = true;
        submitBtn.textContent = '⏳ Processing...';

        // Make API call
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'Prediction failed');
        }

        // Display results
        displayPredictionResult(result, data);

        // Add to history
        addToHistory(data, result);

        // Reset button
        submitBtn.disabled = false;
        submitBtn.textContent = '🔮 Generate Prediction';

    } catch (error) {
        alert(`Error: ${error.message}`);
        console.error('Error:', error);
    }
}

// Display prediction result
function displayPredictionResult(result, data) {
    const resultContainer = document.getElementById('resultContainer');
    const resultContent = document.getElementById('resultContent');

    const predictionClass = result.prediction === 'Positive' ? 'prediction-positive' : 'prediction-negative';
    const riskColor = result.risk_level === 'HIGH' ? 'danger' : result.risk_level === 'MEDIUM' ? 'warning' : 'success';

    const html = `
        <div class="${predictionClass}">
            <h3>${result.prediction === 'Positive' ? '⚠️ POSITIVE' : '✅ NEGATIVE'} for Alzheimer's Disease</h3>
            <p>Patient: ${data.patient_name} (ID: ${data.patient_id})</p>
            <p>Age: ${data.age} years | Date: ${new Date().toLocaleString()}</p>
        </div>

        <div class="metrics">
            <div class="metric">
                <div class="metric-label">Prediction</div>
                <div class="metric-value">${result.prediction}</div>
            </div>
            <div class="metric">
                <div class="metric-label">Confidence</div>
                <div class="metric-value">${(result.confidence * 100).toFixed(1)}%</div>
            </div>
            <div class="metric">
                <div class="metric-label">Risk Level</div>
                <div class="metric-value">${result.risk_level}</div>
            </div>
        </div>

        <div style="background-color: #f9f9f9; padding: 15px; border-radius: 4px; margin-top: 20px;">
            <h4>Assessment Summary:</h4>
            <ul>
                <li>MMSE Score: ${data.mmse_score}</li>
                <li>MoCA Score: ${data.moca_score}</li>
                <li>FAQ Score: ${data.faq_score}</li>
                <li>Functional Status: ${getAdlStatus(data.adl_score)}</li>
            </ul>
        </div>

        <div style="background-color: #fff3cd; padding: 15px; border-radius: 4px; margin-top: 20px; border-left: 5px solid #ff9800;">
            <strong>⚠️ IMPORTANT DISCLAIMER:</strong>
            <p>This prediction is AI-generated and should NOT be used for clinical diagnosis. 
            Please consult with qualified healthcare professionals for proper evaluation and treatment recommendations.</p>
        </div>
    `;

    resultContent.innerHTML = html;
    resultContainer.classList.remove('hidden');

    // Scroll to results
    resultContainer.scrollIntoView({ behavior: 'smooth' });
}

// Get ADL status
function getAdlStatus(score) {
    if (score >= 8) return 'Independent';
    if (score >= 5) return 'Partially Dependent';
    return 'Dependent';
}

// Add to history
function addToHistory(data, result) {
    const historyRecord = {
        timestamp: new Date().toLocaleString(),
        patient_name: data.patient_name,
        patient_id: data.patient_id,
        age: data.age,
        prediction: result.prediction,
        confidence: (result.confidence * 100).toFixed(1) + '%',
        risk_level: result.risk_level
    };

    predictionHistory.unshift(historyRecord);
    updateHistoryDisplay();
}

// Load history from localStorage
function loadHistory() {
    const saved = localStorage.getItem('predictionHistory');
    if (saved) {
        predictionHistory = JSON.parse(saved);
        updateHistoryDisplay();
    }
}

// Update history display
function updateHistoryDisplay() {
    const historyContainer = document.getElementById('historyContainer');
    const exportBtn = document.getElementById('exportBtn');

    if (predictionHistory.length === 0) {
        historyContainer.innerHTML = '<p class="no-data">No predictions yet</p>';
        exportBtn.classList.add('hidden');
        return;
    }

    let html = `
        <table class="history-table">
            <thead>
                <tr>
                    <th>Timestamp</th>
                    <th>Patient Name</th>
                    <th>Patient ID</th>
                    <th>Age</th>
                    <th>Prediction</th>
                    <th>Confidence</th>
                    <th>Risk Level</th>
                </tr>
            </thead>
            <tbody>
    `;

    predictionHistory.forEach(record => {
        const predictionClass = record.prediction === 'Positive' ? 'style="color: red;"' : 'style="color: green;"';
        html += `
            <tr>
                <td>${record.timestamp}</td>
                <td>${record.patient_name}</td>
                <td>${record.patient_id}</td>
                <td>${record.age}</td>
                <td ${predictionClass}><strong>${record.prediction}</strong></td>
                <td>${record.confidence}</td>
                <td>${record.risk_level}</td>
            </tr>
        `;
    });

    html += `
            </tbody>
        </table>
    `;

    historyContainer.innerHTML = html;
    exportBtn.classList.remove('hidden');

    // Save to localStorage
    localStorage.setItem('predictionHistory', JSON.stringify(predictionHistory));
}

// Export history as CSV
function exportHistory() {
    if (predictionHistory.length === 0) {
        alert('No history to export');
        return;
    }

    const headers = Object.keys(predictionHistory[0]);
    const csvContent = [
        headers.join(','),
        ...predictionHistory.map(record =>
            headers.map(header =>
                `"${String(record[header]).replace(/"/g, '""')}"`
            ).join(',')
        )
    ].join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);

    link.setAttribute('href', url);
    link.setAttribute('download', `prediction_history_${new Date().toISOString().split('T')[0]}.csv`);
    link.style.visibility = 'hidden';

    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Health check on load
async function checkServerHealth() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (!response.ok) {
            console.warn('Server health check failed');
        }
    } catch (error) {
        console.warn('Cannot connect to API server:', error);
    }
}

// Run health check
checkServerHealth();
