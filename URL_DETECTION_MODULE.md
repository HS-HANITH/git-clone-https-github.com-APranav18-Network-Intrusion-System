# Malicious URL Detection & Threat Intelligence Module

## Overview

The **Malicious URL Detection & Threat Intelligence Module** is an advanced cybersecurity feature integrated into the AI-NIDS platform that analyzes URLs for malicious content, phishing attempts, malware distribution, ransomware indicators, and other cyber threats.

## Features

### 1. **Real-Time URL Scanning**
- Scan individual URLs instantly
- Bulk scan up to 100 URLs at once
- Rescan URLs to get latest threat intelligence
- Automatic caching of previous scans

### 2. **VirusTotal Integration**
- Access to 90+ antivirus engines
- Malicious score from multiple vendors
- Suspicious detection tracking
- Community reputation scoring
- Advanced category classification

### 3. **Threat Detection Engine**
Detects:
- 🎣 **Phishing URLs** - Malicious login pages and credential harvesters
- 🦠 **Malware Distribution** - Links hosting malicious software
- 🚨 **Ransomware Indicators** - URLs related to ransomware campaigns
- 💰 **Scam Websites** - Fake payment gateways and get-rich-quick schemes
- 🤖 **DDoS/Botnet Domains** - Command & control infrastructure
- 🔄 **Suspicious Redirects** - Malicious URL redirects
- 📎 **Unsafe Shortened URLs** - Hidden destination links
- 🏦 **Fake Payment Gateways** - Payment processing fraud

### 4. **AI-Based Risk Classification**
- **Safe** (Green) - No malicious indicators detected
- **Suspicious** (Yellow) - Some warning signs present
- **Dangerous** (Red) - Multiple malicious indicators confirmed

### 5. **Modern Cybersecurity Dashboard**
- **Professional UI** - Hacker-style threat monitoring visuals
- **Real-time Updates** - Instant scan results
- **Dark Mode** - Cybersecurity-themed interface with glassmorphism
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Visual Indicators** - Color-coded risk levels with icons

### 6. **Comprehensive Analytics**
- Scan history and statistics
- Risk distribution charts
- Threat category tracking
- User analytics dashboard

### 7. **Advanced Features**
- ✅ Downloadable PDF reports
- 📊 Real-time threat logs
- 🔔 Security notifications
- 🛡️ Scan history with detailed analysis
- 📈 Statistics and trends
- 🎯 Confidence scoring system

## Installation & Setup

### Step 1: Install Dependencies

The required packages are already in `requirements.txt`. If needed, install manually:

```bash
pip install requests virustotal-api reportlab
```

### Step 2: Configure VirusTotal API Key

1. **Get your API key:**
   - Visit [VirusTotal](https://www.virustotal.com/)
   - Sign up for a free account
   - Go to Settings → API Key
   - Copy your API key

2. **Set the environment variable:**

   **Windows (PowerShell):**
   ```powershell
   $env:VIRUSTOTAL_API_KEY = "your-virustotal-api-key-here"
   ```

   **Windows (Command Prompt):**
   ```cmd
   set VIRUSTOTAL_API_KEY=your-virustotal-api-key-here
   ```

   **Linux/Mac:**
   ```bash
   export VIRUSTOTAL_API_KEY="your-virustotal-api-key-here"
   ```

3. **Or add to `.env` file:**
   ```
   VIRUSTOTAL_API_KEY=your-virustotal-api-key-here
   ```

### Step 3: Database Migration

The new `URLScan` model has been added to the database. On first run, it will automatically create the necessary tables.

To manually initialize:
```bash
python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
```

## Usage

### 1. **Accessing the URL Analyzer**

Navigate to:
```
http://localhost:5000/url-analysis/
```

### 2. **Single URL Analysis**

1. Enter a URL in the input box
2. Click "🔍 Analyze URL"
3. Wait for the scan to complete (usually 5-10 seconds)
4. Review the results with:
   - Risk level (Safe/Suspicious/Dangerous)
   - Risk percentage score
   - VirusTotal vendor detections
   - Specific threat classifications
   - Security recommendations

### 3. **Bulk URL Scanning**

Use the API endpoint for bulk scanning:

```bash
curl -X POST http://localhost:5000/url-analysis/bulk-scan \
  -H "Content-Type: application/json" \
  -d '{
    "urls": [
      "https://example.com",
      "https://test.com",
      "https://sample.org"
    ]
  }'
```

### 4. **View Scan History**

- Automatically displayed on the dashboard
- Filter by risk level
- View detailed analysis for each scan
- Export reports (coming soon)

### 5. **Generate Security Report**

```bash
GET /url-analysis/scan/<scan_id>/report
```

Returns a PDF report with:
- Scan information
- Risk analysis
- Threat detection results
- Security recommendations

## API Endpoints

### Scan a URL
```
POST /url-analysis/scan
Content-Type: application/json

{
  "url": "https://example.com",
  "force_rescan": false
}

Response:
{
  "id": 1,
  "url": "https://example.com",
  "domain": "example.com",
  "risk_level": "safe",
  "risk_percentage": 5.0,
  "confidence_score": 0.95,
  "virustotal_malicious_count": 0,
  "virustotal_suspicious_count": 0,
  "virustotal_total_vendors": 70,
  "is_phishing": false,
  "is_malware": false,
  "is_ransomware": false,
  ...
}
```

### Get Scan History
```
GET /url-analysis/history?page=1&per_page=20&risk_level=dangerous

Response:
{
  "total": 150,
  "pages": 8,
  "current_page": 1,
  "scans": [...]
}
```

### Get Scan Details
```
GET /url-analysis/scan/<scan_id>
```

### Get Statistics
```
GET /url-analysis/statistics

Response:
{
  "total_scans": 150,
  "dangerous_count": 25,
  "suspicious_count": 45,
  "safe_count": 80,
  "phishing_count": 12,
  "malware_count": 8,
  ...
}
```

### Bulk Scan URLs
```
POST /url-analysis/bulk-scan
Content-Type: application/json

{
  "urls": ["url1", "url2", ...],
  "force_rescan": false
}
```

## Configuration

Edit configuration in `config.py`:

```python
# VirusTotal Settings
VIRUSTOTAL_API_KEY = os.environ.get('VIRUSTOTAL_API_KEY') or None
VIRUSTOTAL_ENABLED = bool(VIRUSTOTAL_API_KEY)
VIRUSTOTAL_TIMEOUT = 30
VIRUSTOTAL_RATE_LIMIT = 4  # Requests per minute

# URL Threat Detection
URL_SCAN_TIMEOUT = 60
URL_SCAN_MAX_RETRIES = 3
URL_SCAN_RETENTION_DAYS = 90

# Risk Thresholds
URL_RISK_THRESHOLDS = {
    'phishing': 0.7,
    'malware': 0.8,
    'ransomware': 0.85,
    'scam': 0.65,
    'ddos_botnet': 0.75,
    'fake_payment': 0.7,
    'suspicious_redirect': 0.6
}
```

## Database Schema

### URLScan Model

```sql
CREATE TABLE url_scans (
    id INTEGER PRIMARY KEY,
    url VARCHAR(2048) NOT NULL,
    domain VARCHAR(255),
    
    -- Risk Assessment
    risk_level VARCHAR(20),  -- safe, suspicious, dangerous
    threat_type VARCHAR(100),
    confidence_score FLOAT,
    risk_percentage FLOAT,
    
    -- VirusTotal Data
    virustotal_scan_id VARCHAR(255),
    virustotal_malicious_count INTEGER,
    virustotal_suspicious_count INTEGER,
    virustotal_undetected_count INTEGER,
    virustotal_total_vendors INTEGER,
    virustotal_last_analysis_date DATETIME,
    
    -- Threat Classification
    is_phishing BOOLEAN,
    is_malware BOOLEAN,
    is_ransomware BOOLEAN,
    is_scam BOOLEAN,
    is_ddos_botnet BOOLEAN,
    is_fake_payment BOOLEAN,
    is_suspicious_redirect BOOLEAN,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME,
    scanned_at DATETIME,
    
    -- User & Status
    user_id INTEGER FOREIGN KEY,
    analysis_status VARCHAR(20),  -- pending, completed, failed
    
    -- Data Storage
    categories TEXT,  -- JSON
    engine_results TEXT,  -- JSON
    detailed_analysis TEXT,  -- JSON
    notes TEXT,
    
    UNIQUE INDEX idx_url_domain (url, domain),
    INDEX idx_risk_timestamp (risk_level, created_at)
);
```

## Threat Detection Logic

### URL Structure Analysis
1. **Protocol Validation** - Checks for standard HTTP/HTTPS
2. **URL Length** - Detects unusually long URLs
3. **IP Address Detection** - Identifies direct IP usage
4. **Subdomain Analysis** - Finds excessive subdomains
5. **Domain Extension** - Flags suspicious TLDs (.tk, .ml, .ga, .cf)
6. **Homograph Detection** - Detects lookalike domains
7. **URL Obfuscation** - Identifies encoding/obfuscation

### Keyword-Based Analysis
- Phishing patterns: "verify", "confirm", "update", "account", "password"
- Malware patterns: "malware", "trojan", "ransomware", "exploit"
- Scam patterns: "free", "prize", "winner", "claim", "reward"
- DDoS/Botnet: "botnet", "ddos", "attack", "flood"

### VirusTotal Integration
- Aggregates detection from 90+ antivirus engines
- Calculates malicious/suspicious percentage
- Analyzes community voting
- Categorizes threat types

## Performance & Limitations

### Rate Limiting
- **Free VirusTotal API**: 4 requests per minute
- **Premium API**: Higher limits available
- Implemented automatic retry with exponential backoff

### Timeouts
- Default scan timeout: 60 seconds
- VirusTotal API timeout: 30 seconds
- Graceful fallback to local analysis if API fails

### Retention Policy
- Scans retained for 90 days (configurable)
- Automatic cleanup of old scans
- User can manually delete scan history

## Troubleshooting

### "API key required" Error
- Ensure `VIRUSTOTAL_API_KEY` is set in environment
- Check API key validity on VirusTotal website
- Verify rate limit hasn't been exceeded

### Timeout Errors
- VirusTotal API may be slow - increase timeout in config
- Check internet connection
- Retry the scan

### Database Errors
- Run `db.create_all()` to create tables
- Check database permissions
- Verify SQLAlchemy configuration

### URL Not Being Scanned
- Validate URL format
- Check if URL is valid and accessible
- Ensure analysis_status is not "pending" (still processing)

## Security Best Practices

1. **API Key Management**
   - Never commit API keys to version control
   - Use environment variables
   - Rotate keys periodically
   - Use separate keys for dev/prod

2. **User Data**
   - All scans associated with user IDs
   - Users can only view their own scans
   - Admin users can view all scans
   - Implement proper access controls

3. **Rate Limiting**
   - Implement rate limiting per user
   - Monitor API usage
   - Set quotas to prevent abuse
   - Log all scans for audit trail

## Future Enhancements

- [ ] Machine Learning models for better classification
- [ ] Integration with more threat intelligence sources
- [ ] Browser extension for real-time URL scanning
- [ ] Email gateway integration
- [ ] Automated threat response
- [ ] Advanced analytics and reporting
- [ ] Mobile app
- [ ] API for third-party integration
- [ ] Dark web URL monitoring
- [ ] Behavioral analysis

## Support & Contributing

For issues, feature requests, or contributions:
1. Create an issue on GitHub
2. Submit a pull request with improvements
3. Join the community discussions
4. Contact the development team

## License

This module is part of AI-NIDS and follows the same license terms.

## Changelog

### Version 1.0.0 (2024-2026)
- Initial release with URL analysis
- VirusTotal API integration
- Threat detection engine
- Modern dashboard UI
- Bulk scanning capability
- PDF report generation

---

**Last Updated:** May 2026
**Status:** Active Development
**Version:** 1.0.0
