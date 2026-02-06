# backend/detector.py

import re
from patterns import *
from urllib.parse import urlparse

class PhishingDetector:
    
    def __init__(self):
        self.risk_score = 0
        self.issues = []
    
    def analyze_email(self, sender, subject, body):
        """Main email analysis function"""
        self.risk_score = 0
        self.issues = []
        
        # Check sender
        self._check_sender(sender)
        
        # Check subject
        self._check_subject(subject)
        
        # Check body content
        self._check_content(body)
        
        # Extract and check URLs
        urls = self._extract_urls(body)
        for url in urls:
            self._check_url(url)
        
        # Calculate risk level
        risk_level = self._calculate_risk()
        
        return {
            'risk_level': risk_level,
            'risk_score': self.risk_score,
            'issues': self.issues,
            'urls_found': urls
        }
    
    def _check_sender(self, sender):
        """Check sender email"""
        # Check if sender domain matches display name
        if '@' in sender:
            domain = sender.split('@')[1]
            
            # Check for typosquatting
            is_typo, msg = check_typosquatting(domain)
            if is_typo:
                self.risk_score += 30
                self.issues.append(f"Suspicious sender domain: {msg}")
            
            # Check for suspicious TLD
            is_suspicious, msg = check_suspicious_tld(domain)
            if is_suspicious:
                self.risk_score += 20
                self.issues.append(f"Sender using suspicious domain: {msg}")
    
    def _check_subject(self, subject):
        """Check email subject"""
        urgency_words = check_urgency(subject)
        if urgency_words:
            self.risk_score += 15
            self.issues.append(f"Urgency tactics in subject: {', '.join(urgency_words)}")
    
    def _check_content(self, body):
        """Check email body content"""
        # Check urgency
        urgency_words = check_urgency(body)
        if len(urgency_words) >= 3:
            self.risk_score += 25
            self.issues.append(f"Multiple urgency keywords: {', '.join(urgency_words[:3])}")
        
        # Check for excessive grammar errors (simple check)
        if body.count('!!') > 2 or body.count('???') > 2:
            self.risk_score += 10
            self.issues.append("Excessive punctuation (common in phishing)")
    
    def _extract_urls(self, text):
        """Extract URLs from text"""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, text)
        return urls
    
    def _check_url(self, url):
        """Check individual URL"""
        try:
            parsed = urlparse(url)
            domain = parsed.netloc
            
            # Check for typosquatting
            is_typo, msg = check_typosquatting(domain)
            if is_typo:
                self.risk_score += 35
                self.issues.append(f"Fake URL detected: {msg}")
            
            # Check for IP address instead of domain
            if re.match(r'\d+\.\d+\.\d+\.\d+', domain):
                self.risk_score += 25
                self.issues.append("URL uses IP address instead of domain name")
            
            # Check for HTTPS
            if parsed.scheme != 'https':
                self.risk_score += 15
                self.issues.append(f"URL not secure (no HTTPS): {url}")
            
            # Check suspicious TLD
            is_suspicious, msg = check_suspicious_tld(domain)
            if is_suspicious:
                self.risk_score += 20
                self.issues.append(f"URL uses suspicious domain: {msg}")
                
        except Exception as e:
            self.risk_score += 10
            self.issues.append(f"Invalid URL format: {url}")
    
    def _calculate_risk(self):
        """Calculate risk level based on score"""
        if self.risk_score >= 60:
            return "HIGH"
        elif self.risk_score >= 30:
            return "MEDIUM"
        else:
            return "LOW"

# Quick test
if __name__ == "__main__":
    detector = PhishingDetector()
    
    test_email = {
        'sender': 'support@paypa1.com',
        'subject': 'URGENT: Account Suspended',
        'body': 'Your account will be closed immediately. Click here: http://paypal-verify.tk/login'
    }
    
    result = detector.analyze_email(
        test_email['sender'],
        test_email['subject'],
        test_email['body']
    )
    
    print(f"Risk Level: {result['risk_level']}")
    print(f"Risk Score: {result['risk_score']}")
    print("Issues found:")
    for issue in result['issues']:
        print(f"  - {issue}")