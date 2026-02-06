# backend/app.py

from flask import Flask, request, jsonify, render_template
from detector import PhishingDetector
import os

app = Flask(__name__, 
            template_folder='../frontend',
            static_folder='../frontend')

detector = PhishingDetector()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze email endpoint"""
    try:
        data = request.json
        
        sender = data.get('sender', '')
        subject = data.get('subject', '')
        body = data.get('body', '')
        
        # Perform analysis
        result = detector.analyze_email(sender, subject, body)
        
        # Add recommendations
        result['recommendations'] = get_recommendations(result['risk_level'])
        
        return jsonify({
            'success': True,
            'result': result
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/check-url', methods=['POST'])
def check_url():
    """Quick URL check endpoint"""
    try:
        data = request.json
        url = data.get('url', '')
        
        # Simple URL check
        detector_temp = PhishingDetector()
        detector_temp._check_url(url)
        
        risk_level = detector_temp._calculate_risk()
        
        return jsonify({
            'success': True,
            'risk_level': risk_level,
            'risk_score': detector_temp.risk_score,
            'issues': detector_temp.issues
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def get_recommendations(risk_level):
    """Get recommendations based on risk"""
    if risk_level == "HIGH":
        return [
            "DO NOT click any links in this email",
            "DO NOT reply or provide any information",
            "Delete this email immediately",
            "Report as phishing to your email provider",
            "If claiming to be from a company, contact them directly using official channels"
        ]
    elif risk_level == "MEDIUM":
        return [
            "Be cautious - verify sender before taking action",
            "Do not click links - visit website directly by typing URL",
            "Check sender email address carefully",
            "Look for other warning signs",
            "When in doubt, contact the company directly"
        ]
    else:
        return [
            "Email appears relatively safe",
            "Still verify sender if unexpected",
            "Hover over links before clicking",
            "Keep security software updated"
        ]

if __name__ == '__main__':
    app.run(debug=True, port=5000)