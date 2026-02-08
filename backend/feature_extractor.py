import re
from urllib.parse import urlparse

def extract_features(url):
    """
    Extracts lexical features from a URL to match the training dataset.
    Features based on 'Phishing_Legitimate_full.csv' subset.
    """
    features = {}
    
    # Parse URL
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url
    
    parsed = urlparse(url)
    hostname = parsed.netloc
    path = parsed.path
    query = parsed.query
    
    # 1. UrlLength
    features['UrlLength'] = len(url)
    
    # 2. NumDots
    features['NumDots'] = url.count('.')
    
    # 3. NumDash
    features['NumDash'] = url.count('-')
    
    # 4. AtSymbol (@)
    features['AtSymbol'] = 1 if '@' in url else 0
    
    # 5. TildeSymbol (~)
    features['TildeSymbol'] = 1 if '~' in url else 0
    
    # 6. NumUnderscore (_)
    features['NumUnderscore'] = url.count('_')
    
    # 7. NumPercent (%)
    features['NumPercent'] = url.count('%')
    
    # 8. NumQueryComponents
    features['NumQueryComponents'] = len(query.split('&')) if query else 0
    
    # 9. NumAmpersand (&)
    features['NumAmpersand'] = url.count('&')
    
    # 10. NumHash (#)
    features['NumHash'] = url.count('#')
    
    # 11. NumNumericChars
    features['NumNumericChars'] = sum(c.isdigit() for c in url)
    
    # 12. NoHttps (1 if Https is missing, based on dataset implication)
    features['NoHttps'] = 0 if parsed.scheme == 'https' else 1
    
    # 13. IpAddress (Check if hostname is IP)
    features['IpAddress'] = 1 if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', hostname) else 0
    
    # 14. HostnameLength
    features['HostnameLength'] = len(hostname)
    
    # 15. PathLength
    features['PathLength'] = len(path)
    
    # 16. QueryLength
    features['QueryLength'] = len(query)

    # 17. DoubleSlashInPath
    features['DoubleSlashInPath'] = 1 if '//' in path else 0
    
    return features

def get_feature_vector(url):
    """Returns a list of feature values in the correct order for the model."""
    f = extract_features(url)
    # Order must match the training columns order exactly
    return [
        f['NumDots'], f['UrlLength'], f['NumDash'], f['AtSymbol'],
        f['TildeSymbol'], f['NumUnderscore'], f['NumPercent'], f['NumQueryComponents'],
        f['NumAmpersand'], f['NumHash'], f['NumNumericChars'], f['NoHttps'],
        f['IpAddress'], f['HostnameLength'], f['PathLength'], f['QueryLength'],
        f['DoubleSlashInPath']
    ]

# Columns to select from the dataset for training
SELECTED_COLUMNS = [
    'NumDots', 'UrlLength', 'NumDash', 'AtSymbol',
    'TildeSymbol', 'NumUnderscore', 'NumPercent', 'NumQueryComponents',
    'NumAmpersand', 'NumHash', 'NumNumericChars', 'NoHttps',
    'IpAddress', 'HostnameLength', 'PathLength', 'QueryLength',
    'DoubleSlashInPath'
]
