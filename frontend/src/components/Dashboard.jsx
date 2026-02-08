import React, { useState, useEffect } from 'react';

const Dashboard = () => {
    const [url, setUrl] = useState('');
    const [text, setText] = useState('');
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [mode, setMode] = useState('url'); // 'url' or 'text'
    const [history, setHistory] = useState([]);

    // Load history from localStorage on mount
    useEffect(() => {
        const savedHistory = localStorage.getItem('scanHistory');
        if (savedHistory) {
            setHistory(JSON.parse(savedHistory));
        }
    }, []);

    const saveToHistory = (newScan) => {
        const updatedHistory = [newScan, ...history].slice(0, 50); // Keep last 50
        setHistory(updatedHistory);
        localStorage.setItem('scanHistory', JSON.stringify(updatedHistory));
    };

    const handleScan = async () => {
        setLoading(true);
        setResult(null);
        try {
            const endpoint = mode === 'url' ? 'http://localhost:8000/scan/url' : 'http://localhost:8000/scan/text';
            const body = mode === 'url' ? { url } : { text };

            const response = await fetch(endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(body),
            });

            const data = await response.json();
            setResult(data);

            // Create record for history
            const scanRecord = {
                id: Date.now(),
                type: mode,
                content: mode === 'url' ? url : (text.length > 30 ? text.substring(0, 30) + '...' : text),
                result: data.status,
                score: data.score,
                timestamp: new Date().toISOString()
            };

            saveToHistory(scanRecord);

        } catch (error) {
            console.error("Error scanning:", error);
            setResult({ error: "Failed to connect to backend" });
        } finally {
            setLoading(false);
        }
    };

    const clearHistory = () => {
        setHistory([]);
        localStorage.removeItem('scanHistory');
    };

    // Calculate statistics
    const totalScans = history.length;
    const phishingCount = history.filter(h => h.result === 'phishing').length;
    const safeCount = history.filter(h => h.result === 'safe').length;

    return (
        <div className="max-w-6xl mx-auto p-6 grid grid-cols-1 lg:grid-cols-3 gap-6">

            {/* Main Scanner Section */}
            <div className="lg:col-span-2 space-y-6">
                <h1 className="text-3xl font-bold text-center text-blue-600">AI Phishing Detection</h1>

                <div className="bg-white rounded-lg shadow-md p-6">
                    <div className="flex space-x-4 mb-6">
                        <button
                            className={`px-4 py-2 rounded-md font-medium transition-colors ${mode === 'url' ? 'bg-blue-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'}`}
                            onClick={() => setMode('url')}
                        >
                            URL Scanner
                        </button>
                        <button
                            className={`px-4 py-2 rounded-md font-medium transition-colors ${mode === 'text' ? 'bg-blue-500 text-white' : 'bg-gray-100 text-gray-600 hover:bg-gray-200'}`}
                            onClick={() => setMode('text')}
                        >
                            Text Analysis
                        </button>
                    </div>

                    <div className="mb-4">
                        {mode === 'url' ? (
                            <input
                                type="text"
                                placeholder="Enter URL to scan..."
                                className="w-full p-3 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                                value={url}
                                onChange={(e) => setUrl(e.target.value)}
                            />
                        ) : (
                            <textarea
                                placeholder="Paste email or SMS content here..."
                                className="w-full p-3 border border-gray-300 rounded-md h-32 focus:outline-none focus:ring-2 focus:ring-blue-500"
                                value={text}
                                onChange={(e) => setText(e.target.value)}
                            />
                        )}
                    </div>

                    <button
                        onClick={handleScan}
                        disabled={loading || (mode === 'url' ? !url : !text)}
                        className="w-full bg-green-500 hover:bg-green-600 text-white font-bold py-3 rounded-md transition duration-200 disabled:opacity-50"
                    >
                        {loading ? 'Scanning...' : 'Scan Now'}
                    </button>
                </div>

                {result && (
                    <div className={`rounded-lg shadow-md p-6 text-center ${result.status === 'phishing' ? 'bg-red-50 border-l-4 border-red-500' : result.status === 'safe' ? 'bg-green-50 border-l-4 border-green-500' : 'bg-yellow-50'}`}>
                        <h2 className="text-2xl font-bold mb-2">
                            {result.error ? 'Error' : result.status === 'phishing' ? 'Warning: Phishing Detected!' : 'Safe'}
                        </h2>
                        {result.score !== undefined && (
                            <p className="text-gray-700">Confidence Score: <span className="font-semibold">{(result.score * 100).toFixed(2)}%</span></p>
                        )}
                        {result.error && <p className="text-red-500">{result.error}</p>}
                    </div>
                )}
            </div>

            {/* Sidebar: Stats & History */}
            <div className="lg:col-span-1 space-y-6">
                {/* Statistics Card */}
                <div className="bg-white rounded-lg shadow-md p-6">
                    <h2 className="text-xl font-bold mb-4 text-gray-800">Statistics</h2>
                    <div className="grid grid-cols-3 gap-2 text-center">
                        <div className="p-2 bg-gray-50 rounded">
                            <div className="text-2xl font-bold text-gray-700">{totalScans}</div>
                            <div className="text-xs text-gray-500">Total</div>
                        </div>
                        <div className="p-2 bg-red-50 rounded">
                            <div className="text-2xl font-bold text-red-600">{phishingCount}</div>
                            <div className="text-xs text-gray-500">Phishing</div>
                        </div>
                        <div className="p-2 bg-green-50 rounded">
                            <div className="text-2xl font-bold text-green-600">{safeCount}</div>
                            <div className="text-xs text-gray-500">Safe</div>
                        </div>
                    </div>
                </div>

                {/* History Card */}
                <div className="bg-white rounded-lg shadow-md p-6 h-96 flex flex-col">
                    <div className="flex justify-between items-center mb-4">
                        <h2 className="text-xl font-bold text-gray-800">Local History</h2>
                        {history.length > 0 && (
                            <button onClick={clearHistory} className="text-xs text-red-500 hover:text-red-700 hover:underline">
                                Clear
                            </button>
                        )}
                    </div>

                    <div className="flex-1 overflow-y-auto space-y-3 pr-2">
                        {history.length === 0 ? (
                            <p className="text-gray-500 text-sm italic text-center mt-10">No scans yet.</p>
                        ) : (
                            history.map((item) => (
                                <div key={item.id} className="p-3 border rounded-md text-sm border-gray-100 shadow-sm hover:shadow-md transition-shadow">
                                    <div className="flex justify-between items-center mb-1">
                                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase tracking-wider ${item.result === 'phishing' ? 'bg-red-100 text-red-700' : 'bg-green-100 text-green-700'}`}>
                                            {item.result}
                                        </span>
                                        <span className="text-gray-400 text-[10px]">
                                            {new Date(item.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                                        </span>
                                    </div>
                                    <div className="flex items-center justify-between">
                                        <p className="text-gray-600 truncate flex-1 mr-2" title={item.content}>
                                            {item.type === 'url' ? '🔗 ' : '📝 '}
                                            {item.content}
                                        </p>
                                        <span className="text-xs font-semibold text-gray-500">{(item.score * 100).toFixed(0)}%</span>
                                    </div>
                                </div>
                            ))
                        )}
                    </div>
                </div>
            </div>

        </div>
    );
};

export default Dashboard;
