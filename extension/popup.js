document.addEventListener('DOMContentLoaded', function() {
    // Get current tab URL
    chrome.tabs.query({active: true, currentWindow: true}, function(tabs) {
        const currentUrl = tabs[0].url;
        document.getElementById('url-display').textContent = currentUrl;
    });

    // Check button click
    document.getElementById('check-btn').addEventListener('click', function() {
        chrome.tabs.query({active: true, currentWindow: true}, function(tabs) {
            const url = tabs[0].url;
            checkURL(url);
        });
    });
});

async function checkURL(url) {
    const resultDiv = document.getElementById('result');
    resultDiv.innerHTML = '<p>Checking...</p>';

    try {
        const response = await fetch('http://localhost:5000/check-url', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (data.success) {
            let statusClass = 'safe';
            if (data.risk_level === 'HIGH') statusClass = 'danger';
            else if (data.risk_level === 'MEDIUM') statusClass = 'warning';

            resultDiv.innerHTML = `
                <div class="status ${statusClass}">
                    ${data.risk_level} RISK
                </div>
                <p><strong>Score:</strong> ${data.risk_score}/100</p>
                ${data.issues.length > 0 ? '<p><strong>Issues:</strong></p><ul style="padding-left: 20px;">' + data.issues.map(i => `<li>${i}</li>`).join('') + '</ul>' : '<p>No issues detected</p>'}
            `;
        } else {
            resultDiv.innerHTML = '<p style="color: red;">Error checking URL</p>';
        }
    } catch (error) {
        resultDiv.innerHTML = '<p style="color: red;">Could not connect to PhishGuard service. Make sure the backend is running.</p>';
    }
}