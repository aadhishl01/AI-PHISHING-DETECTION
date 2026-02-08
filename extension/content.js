// Listen for messages from background script
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === "alert_phishing") {
        const warning = document.createElement('div');
        warning.style.position = 'fixed';
        warning.style.top = '0';
        warning.style.left = '0';
        warning.style.width = '100%';
        warning.style.backgroundColor = '#ff4d4d';
        warning.style.color = 'white';
        warning.style.textAlign = 'center';
        warning.style.padding = '10px';
        warning.style.zIndex = '999999';
        warning.style.fontWeight = 'bold';
        warning.style.fontSize = '16px';
        warning.textContent = `WARNING: AI Phishing Detector has identified this page as potentially malicious (${(request.score * 100).toFixed(1)}% confidence). Proceed with caution!`;

        document.body.prepend(warning);
    }
});
