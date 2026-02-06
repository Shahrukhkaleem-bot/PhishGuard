# backend/patterns.py

# Phishing keywords
URGENCY_KEYWORDS = [
    'urgent', 'immediately', 'act now', 'suspended', 
    'verify account', 'confirm identity', 'unusual activity',
    'security alert', 'expire', 'limited time'
]

REWARD_KEYWORDS = [
    'congratulations', 'winner', 'prize', 'claim',
    'free', 'gift', 'bonus', 'reward'
]

THREAT_KEYWORDS = [
    'locked', 'blocked', 'restricted', 'suspended',
    'terminated', 'closed', 'unauthorized'
]

# Suspicious domain patterns
SUSPICIOUS_TLDS = ['.tk', '.ml', '.ga', '.cf', '.gq']

COMMON_TYPOS = {
    'paypal': ['paypa1', 'paypai', 'paypa'],
    'google': ['g00gle', 'gooogle', 'googIe'],
    'facebook': ['facebo0k', 'facebok', 'faceb00k'],
    'amazon': ['amaz0n', 'amazom', 'arnazon'],
    'microsoft': ['micros0ft', 'rnicrosoft', 'microsft']
}

def check_urgency(text):
    """Check for urgency keywords"""
    text_lower = text.lower()
    found_keywords = []
    
    for keyword in URGENCY_KEYWORDS:
        if keyword in text_lower:
            found_keywords.append(keyword)
    
    return found_keywords

def check_typosquatting(domain):
    """Check if domain is typosquatting"""
    domain_lower = domain.lower()
    
    for legitimate, typos in COMMON_TYPOS.items():
        for typo in typos:
            if typo in domain_lower:
                return True, f"Looks like {legitimate} but is {typo}"
    
    return False, ""

def check_suspicious_tld(domain):
    """Check for suspicious TLD"""
    for tld in SUSPICIOUS_TLDS:
        if domain.endswith(tld):
            return True, f"Uses free domain extension {tld}"
    
    return False, ""