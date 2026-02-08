document.addEventListener('DOMContentLoaded', function () {
    chrome.tabs.query({ active: true, currentWindow: true }, function (tabs) {
        const activeTab = tabs[0];
        if (activeTab.url) {
            checkUrl(activeTab.url);
        }
    });

    document.getElementById('rescan').addEventListener('click', () => {
        chrome.tabs.query({ active: true, currentWindow: true }, function (tabs) {
            const activeTab = tabs[0];
            if (activeTab.url) {
                document.getElementById('status').className = 'unknown';
                document.getElementById('status').innerText = 'Checking...';
                checkUrl(activeTab.url);
            }
        });
    });
});

function checkUrl(url) {
    fetch('http://localhost:8000/scan/url', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: url }),
    })
        .then(response => response.json())
        .then(data => {
            const statusDiv = document.getElementById('status');
            const detailsP = document.getElementById('details');

            if (data.status === 'phishing') {
                statusDiv.className = 'phishing';
                statusDiv.innerText = 'PHISHING DETECTED';
                detailsP.innerText = `Confidence: ${(data.score * 100).toFixed(1)}%`;
            } else {
                statusDiv.className = 'safe';
                statusDiv.innerText = 'Safe';
                detailsP.innerText = `Confidence: ${(100 - (data.score * 100)).toFixed(1)}% Safe`;
            }
        })
        .catch(error => {
            document.getElementById('status').innerText = 'Error connecting to backend';
            console.error('Error:', error);
        });
}
