async function analyzeEmail() {
    const sender = document.getElementById('sender').value;
    const subject = document.getElementById('subject').value;
    const body = document.getElementById('body').value;

    if (!sender || !subject || !body) {
        alert('Please fill in all fields');
        return;
    }

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                sender: sender,
                subject: subject,
                body: body
            })
        });

        const data = await response.json();

        if (data.success) {
            displayResults(data.result);
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        alert('Error analyzing email: ' + error);
    }
}

function displayResults(result) {
    const resultsDiv = document.getElementById('results');
    resultsDiv.style.display = 'block';

    // Risk badge
    const riskBadge = document.getElementById('risk-badge');
    riskBadge.className = `risk-badge risk-${result.risk_level}`;
    riskBadge.innerHTML = `
        <div>Risk Level: ${result.risk_level}</div>
        <div style="font-size: 0.8em; margin-top: 5px;">Score: ${result.risk_score}/100</div>
    `;

    // Issues
    const issuesList = document.getElementById('issues');
    issuesList.innerHTML = result.issues.length > 0 
        ? result.issues.map(issue => `<li>${issue}</li>`).join('')
        : '<li>No major issues detected</li>';

    // Recommendations
    const recList = document.getElementById('recommendations');
    recList.innerHTML = result.recommendations.map(rec => `<li>${rec}</li>`).join('');

    // URLs
    const urlsList = document.getElementById('urls');
    urlsList.innerHTML = result.urls_found.length > 0
        ? result.urls_found.map(url => `<li>${url}</li>`).join('')
        : '<li>No URLs found</li>';

    // Scroll to results
    resultsDiv.scrollIntoView({ behavior: 'smooth' });
}

async function checkURL() {
    const url = document.getElementById('quick-url').value;

    if (!url) {
        alert('Please enter a URL');
        return;
    }

    try {
        const response = await fetch('/check-url', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        const resultDiv = document.getElementById('url-result');
        resultDiv.style.display = 'block';

        if (data.success) {
            resultDiv.className = `risk-${data.risk_level}`;
            resultDiv.innerHTML = `
                <h3>Risk Level: ${data.risk_level}</h3>
                <p>Score: ${data.risk_score}/100</p>
                ${data.issues.length > 0 ? '<ul>' + data.issues.map(i => `<li>${i}</li>`).join('') + '</ul>' : '<p>No issues found</p>'}
            `;
        } else {
            resultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
        }
    } catch (error) {
        alert('Error checking URL: ' + error);
    }
}