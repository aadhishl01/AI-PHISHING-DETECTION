// Background service worker

// Listener for tab updates
chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
    if (changeInfo.status === 'complete' && tab.url) {
        // Basic check to skip internal chrome:// or edge:// URLs
        if (!tab.url.startsWith('http')) return;

        // Send URL to backend for analysis
        fetch('http://localhost:8000/scan/url', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ url: tab.url }),
        })
            .then(response => response.json())
            .then(data => {
                // If phishing detected, send message to content script to alert user
                if (data.status === 'phishing') {
                    chrome.tabs.sendMessage(tabId, { action: "alert_phishing", score: data.score });

                    // Update badge
                    chrome.action.setBadgeText({ text: "!", tabId: tabId });
                    chrome.action.setBadgeBackgroundColor({ color: "#FF0000", tabId: tabId });
                } else {
                    // Safe
                    chrome.action.setBadgeText({ text: "OK", tabId: tabId });
                    chrome.action.setBadgeBackgroundColor({ color: "#00FF00", tabId: tabId });
                }
            })
            .catch(error => {
                console.error('Error checking URL:', error);
            });
    }
});
