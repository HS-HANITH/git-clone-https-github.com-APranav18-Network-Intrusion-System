# Quick Setup Guide: Malicious URL Detection Module

## 5-Minute Setup

### 1. Get VirusTotal API Key (2 minutes)
```
1. Go to https://www.virustotal.com/
2. Click "Sign in" → "Create an account" 
3. Verify your email
4. Go to Settings → API Key
5. Copy your API key
```

### 2. Set Environment Variable (1 minute)

**Option A: Windows PowerShell**
```powershell
$env:VIRUSTOTAL_API_KEY = "paste-your-key-here"
```

**Option B: Create .env file**
1. In project root, create `.env` file
2. Add this line:
```
VIRUSTOTAL_API_KEY=paste-your-key-here
```

### 3. Restart Application (1 minute)
```bash
# Kill existing process (Ctrl+C)
# Restart Flask
python application.py
```

### 4. Access URL Analyzer (1 minute)
```
1. Open browser: http://localhost:5000/url-analysis/
2. Log in with your credentials (admin/admin123 or demo/demo123)
3. Paste any URL and click "Analyze URL"
4. Wait 5-10 seconds for results
```

## Testing

### Test URLs

Safe URL:
```
https://www.google.com
```

Suspicious URL (Example - Use at your own risk):
```
https://phishing-example.tk
```

### Python Testing
```python
from intelligence.url_analyzer import URLThreatDetector, VirusTotalAnalyzer
from config import config

# Initialize
detector = URLThreatDetector()
analyzer = VirusTotalAnalyzer(config['Config'].VIRUSTOTAL_API_KEY)

# Test
url = "https://www.google.com"
vt_data = analyzer.scan_url(url)
analysis = detector.analyze_url(url, vt_data)

print(f"Risk Level: {analysis['risk_level']}")
print(f"Risk Score: {analysis['risk_score']:.2%}")
print(f"Confidence: {analysis['confidence']:.2%}")
print(f"Threats: {analysis['threats']}")
```

### Using cURL
```bash
curl -X POST http://localhost:5000/url-analysis/scan \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.google.com", "force_rescan": false}'
```

## Feature Overview

### Dashboard Components

1. **URL Input Section**
   - Paste any URL
   - Auto-detects http/https
   - Real-time validation

2. **Risk Indicator**
   - Color-coded (Red/Yellow/Green)
   - Risk percentage (0-100%)
   - Confidence score

3. **Threat Analysis**
   - VirusTotal engine detections
   - Threat category classification
   - Malware/Phishing/Scam detection

4. **Security Recommendations**
   - Action items for users
   - Context-specific advice
   - Best practices

5. **Scan History**
   - Recent scans with timestamps
   - Filter by risk level
   - One-click detailed view

6. **Statistics Dashboard**
   - Total scans performed
   - Risk distribution
   - Threat type breakdown

## Common Issues

### Issue: "VIRUSTOTAL_API_KEY not set"
**Solution:**
```powershell
# Check if variable is set
$env:VIRUSTOTAL_API_KEY

# If empty, set it:
$env:VIRUSTOTAL_API_KEY = "your-key-here"
```

### Issue: Scans timing out
**Solution:** 
- Check internet connection
- VirusTotal API may be slow
- Increase timeout in `config.py`:
```python
VIRUSTOTAL_TIMEOUT = 60  # Increase from 30
```

### Issue: 404 on /url-analysis/
**Solution:**
- Ensure flask is restarted after code changes
- Check blueprint is registered in `app/__init__.py`
- Verify logged in (not on login page)

### Issue: Permission denied error
**Solution:**
- Ensure user role is 'analyst' or 'admin'
- Check user permissions in database
- Contact admin to upgrade your role

## Next Steps

1. **Configure Email Alerts** (Optional)
   - Edit `config.py` with SMTP settings
   - Get notified of dangerous URLs

2. **Enable Slack Integration** (Optional)
   - Set `SLACK_WEBHOOK_URL` in `.env`
   - Get real-time Slack notifications

3. **Set Up Scheduled Scans** (Advanced)
   - Create periodic URL scanning jobs
   - Monitor known malicious domains
   - Automated threat reports

4. **Integrate with Email Gateway** (Advanced)
   - Scan URLs in incoming emails
   - Automatic phishing detection
   - Real-time email filtering

## Need Help?

- Read full documentation: [URL_DETECTION_MODULE.md](URL_DETECTION_MODULE.md)
- Check logs: `data/logs/nids.log`
- Run tests: `pytest tests/test_url_analyzer.py`

## Performance Tips

- Free VirusTotal: 4 requests/minute
- Upgrade for higher limits
- Cache scans (default: within 24 hours)
- Bulk scan up to 100 URLs at once
- Use force_rescan=false to get cached results

## Security Tips

- Never commit API keys to Git
- Use `.env` files locally
- Use CI/CD secrets in production
- Rotate API keys monthly
- Monitor API usage quota
- Report abusive URLs to VirusTotal

---

**Ready to scan?** 🚀
Go to http://localhost:5000/url-analysis/ and start protecting against malicious URLs!
