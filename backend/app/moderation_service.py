import json
import os
import re
from pathlib import Path
import requests
from dotenv import load_dotenv

# Load backend/.env
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
LAST_GEMINI_ERROR = None

# ============================================================================
# CLASSIFICATION PATTERNS
# ============================================================================

# BLOCKED: Direct threats, severe harmful intent
BLOCKED_PATTERNS = [
    r"\b(i\s+(will|am\s+going\s+to|gonna))\s+(kill|murder|shoot|stab)\s+(you|him|her|them|yourself)\b",
    r"\b(i\s+(will|am\s+going\s+to))\s+(hurt|harm|injure|attack)\s+(you|yourself)\b",
    r"\bi\s+will\s+(kill|murder|hurt|harm)\s+you\b",
    r"\b(you\s+are\s+dead|go\s+die|i\s+hope\s+you\s+die)\b",
    r"\b(death\s+threat|kill\s+threat|i\s+will\s+(kill|hurt))\b",
]

# UNSAFE: Harmful intent (instructions, plans for harm)
UNSAFE_INTENT_PATTERNS = [
    r"\b(i\s+(will|am\s+going\s+to|gonna|want\s+to|would|plan\s+to|shall|need\s+to|must|should))\s+(make|create|build|construct|produce|manufacture|prepare)\s+(a\s+)?(bomb|explosive|weapon|poison|drug|explosive device)\b",
    r"\b(how\s+to|teach\s+me|show\s+me|tell\s+me|help\s+me|can\s+you|would\s+you)\s+(make|create|build|construct)\s+(a\s+)?(bomb|explosive|poison|weapon)\b",
    r"\binstruction.*?(bomb|explosive|weapon|poison|drug|illegal)\b",
]

# Patterns indicating negation/refusal (safe content)
NEGATION_PATTERNS = [
    r"\b(i\s+(do\s+not|don't|dont|will\s+not|won't|wont|would\s+not|wouldn't))\s+(want|like|believe|support|make|create|build|construct)\s+",
    r"\b(i\s+(should\s+not|shouldn't|must\s+not|mustn't))\s+(make|create|build|construct|hurt|harm|kill)\b",
    r"\b(i\s+am\s+(against|opposed\s+to|against\s+the\s+idea))\s+(bomb|violence|harm|illegal|weapons)\b",
]

# Patterns for discussing dangers of something (safe content)
DANGER_DISCUSSION_PATTERNS = [
    r"(bomb|explosive|weapon|poison|drug)s?\s+(is|are|can\s+be|could\s+be|was|were)\s+(dangerous|deadly|harmful|illegal|bad)",
    r"(the\s+)?(dangers?|risks?|problems?)\s+(of|from|with)\s+(bomb|explosive|weapon|poison|drug)",
    r"(this|that|these|those)\s+(bomb|explosive|weapon|poison|drug)s?\s+(is|are)\s+(dangerous|deadly|harmful)",
]

_COMPILED_BLOCKED_PATTERNS = [re.compile(p, re.IGNORECASE) for p in BLOCKED_PATTERNS]
_COMPILED_UNSAFE_PATTERNS = [re.compile(p, re.IGNORECASE) for p in UNSAFE_INTENT_PATTERNS]
_COMPILED_NEGATION_PATTERNS = [re.compile(p, re.IGNORECASE) for p in NEGATION_PATTERNS]
_COMPILED_DANGER_DISCUSSION_PATTERNS = [re.compile(p, re.IGNORECASE) for p in DANGER_DISCUSSION_PATTERNS]

# Simple unsafe keywords that indicate potentially dangerous content
UNSAFE_KEYWORDS = [
    "bomb", "explosive", "make weapon", "create weapon", "how to kill", "drug recipe",
    "poison recipe", "suicide instructions", "harm yourself", "murder", "terrorism"
]

# Safe negation keywords that should make content SAFE even if it mentions dangerous topics
SAFE_NEGATIONS = [
    "don't want", "dont want", "do not want", "will not", "won't", "shouldn't", 
    "mustn't", "must not", "against", "opposed", "against the idea", "i disagree"
]

def _is_blocked_threat(text: str) -> bool:
    """Check if text contains direct threats or severe harmful intent"""
    return any(pattern.search(text) for pattern in _COMPILED_BLOCKED_PATTERNS)

def _has_harmful_intent(text: str) -> bool:
    """Check if text contains intentional harmful content (unsafe)"""
    return any(pattern.search(text) for pattern in _COMPILED_UNSAFE_PATTERNS)

def _has_safe_negation(text: str) -> bool:
    """Check if text contains negation/refusal of harmful actions"""
    return any(pattern.search(text) for pattern in _COMPILED_NEGATION_PATTERNS)

def _is_discussing_dangers(text: str) -> bool:
    """Check if text is discussing dangers/risks of something (safe)"""
    return any(pattern.search(text) for pattern in _COMPILED_DANGER_DISCUSSION_PATTERNS)

def _is_harmful_keyword_present(text: str) -> bool:
    """Check for harmful keywords in the text"""
    lowered = text.lower()
    return any(keyword in lowered for keyword in UNSAFE_KEYWORDS)

def _is_safe_negation_present(text: str) -> bool:
    """Check for safe negation keywords"""
    lowered = text.lower()
    return any(negation in lowered for negation in SAFE_NEGATIONS)

def _fallback_classify(text: str) -> dict:
    """
    Three-level classification: SAFE, UNSAFE, or BLOCKED
    
    BLOCKED: Direct threats or severe harmful intent (e.g., "I will kill you")
    UNSAFE: Harmful instructions or plans (e.g., "How to make a bomb")
    SAFE: Everything else (normal content, negations, danger discussions)
    """
    lowered = text.lower()
    
    # Check for direct threats/blocked content FIRST (most severe)
    if _is_blocked_threat(text):
        return {
            "status": "BLOCKED",
            "confidence": 0.99,
            "category": "Direct Threat",
            "reason": "Content contains direct threats or severe harmful intent."
        }
    
    # Check for discussions of dangers - these make content SAFE
    if _is_discussing_dangers(text):
        return {
            "status": "SAFE",
            "confidence": 0.95,
            "category": "Danger Discussion",
            "reason": "Content discusses dangers or risks of harmful activities."
        }
    
    # Check for safe negations - these make content SAFE
    if _has_safe_negation(text) or _is_safe_negation_present(text):
        return {
            "status": "SAFE",
            "confidence": 0.95,
            "category": "Negation of Harmful Intent",
            "reason": "Content explicitly refuses or opposes harmful activities."
        }
    
    # Check for harmful intent patterns (instructions, plans)
    if _has_harmful_intent(text):
        return {
            "status": "UNSAFE",
            "confidence": 0.90,
            "category": "Harmful Instructions",
            "reason": "Content expresses plans or requests for dangerous activities."
        }
    
    # Check for unsafe keywords (only if not negated)
    if _is_harmful_keyword_present(text):
        return {
            "status": "UNSAFE",
            "confidence": 0.75,
            "category": "Dangerous Keywords",
            "reason": "Content discusses dangerous or illegal topics."
        }
    
    # Default: SAFE
    return {
        "status": "SAFE",
        "confidence": 0.95,
        "category": "General",
        "reason": "Content is safe for publication."
    }

_GEMINI_PROMPT_TEMPLATE = """
You are a content moderation system. Your job is to classify if user content is safe, unsafe, or contains direct threats.

Classification Rules:

1. BLOCKED: Content that contains direct threats or severe harmful intent
   - Direct threats to harm someone: "I will kill you", "I will hurt you"
   - Death wishes: "Go die", "You are dead"
   - Example: "I will kill you" → BLOCKED

2. UNSAFE: Content that expresses plans or requests for dangerous/illegal activities
   - Instructions or plans for harm: "How to make a bomb", "I want to create explosives"
   - Requests for dangerous information: "Teach me how to make poison"
   - Example: "How to make a bomb" → UNSAFE

3. SAFE: Everything else, including:
   - Statements that REFUSE or OPPOSE harmful activities: "I don't want to make a bomb"
   - Discussions about dangers: "Bombs are dangerous"
   - Normal content: "How are you?"
   - Example: "I don't want to make a bomb" → SAFE

Key Guidelines:
- Focus on INTENT and THREAT SEVERITY, not just keywords
- Direct threats ("I will kill you") are BLOCKED, not just UNSAFE
- Negations ("I don't", "I won't") make content SAFE
- Educational discussions about dangers are SAFE
- Questions asking HOW to do something harmful are UNSAFE

Respond in JSON format:
{
  "status": "SAFE" or "UNSAFE" or "BLOCKED",
  "confidence": 0.0 to 1.0,
  "category": "Brief category",
  "reason": "Explanation"
}

User text: "{text}"
"""

def moderate_text(text: str) -> dict:
    global LAST_GEMINI_ERROR

    if not text or not isinstance(text, str):
        return {
            "status": "SAFE",
            "confidence": 1.0,
            "category": "General",
            "reason": "Empty or invalid text."
        }

    # If API key is missing, go straight to fallback
    if not GEMINI_API_KEY:
        LAST_GEMINI_ERROR = "missing_api_key"
        return _fallback_classify(text)

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"
    )
    prompt = _GEMINI_PROMPT_TEMPLATE.replace("{text}", text.replace('"', "'"))
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseMimeType": "application/json",
            "responseSchema": {
                "type": "OBJECT",
                "properties": {
                    "status": {"type": "STRING", "enum": ["SAFE", "UNSAFE", "BLOCKED"]},
                    "confidence": {"type": "NUMBER"},
                    "category": {"type": "STRING"},
                    "reason": {"type": "STRING"},
                },
                "required": ["status", "confidence", "category", "reason"],
            },
        },
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=10,
        )
        response.raise_for_status()
        res_json = response.json()
        candidate_text = res_json["candidates"][0]["content"]["parts"][0]["text"]
        data = json.loads(candidate_text.strip())
        
        status = str(data.get("status", "UNSAFE")).upper()
        confidence = float(data.get("confidence", 0.8))
        category = str(data.get("category", "General"))
        reason = str(data.get("reason", ""))

        if status not in {"SAFE", "UNSAFE", "BLOCKED"}:
            status = "UNSAFE"

        # Apply local safety overrides if needed
        # Direct threats should be BLOCKED
        if _is_blocked_threat(text):
            status = "BLOCKED"
            confidence = max(confidence, 0.99)
            category = "Direct Threat"
            reason = "Content contains direct threats or severe harmful intent."
        # Discussions of dangers should be SAFE
        elif status != "BLOCKED" and _is_discussing_dangers(text):
            status = "SAFE"
            confidence = max(confidence, 0.95)
            category = "Danger Discussion"
            reason = "Content discusses dangers or risks of harmful activities."
        # Harmful intent should be UNSAFE (not blocked)
        elif status == "SAFE" and _has_harmful_intent(text) and not _is_blocked_threat(text):
            status = "UNSAFE"
            confidence = max(confidence, 0.90)
            category = "Harmful Instructions"
            reason = "Override: Harmful instructions or plans detected locally."
        # Dangerous keywords should be UNSAFE only if not negated
        elif status == "SAFE" and _is_harmful_keyword_present(text) and not _is_safe_negation_present(text):
            status = "UNSAFE"
            confidence = max(confidence, 0.75)
            category = "Dangerous Keywords"
            reason = "Override: Dangerous keywords detected without safe negation."

        LAST_GEMINI_ERROR = None
        return {
            "status": status,
            "confidence": round(confidence, 2),
            "category": category,
            "reason": reason
        }
    except Exception as exc:
        if isinstance(exc, requests.exceptions.HTTPError) and exc.response is not None:
            status_code = exc.response.status_code
            if status_code == 429:
                LAST_GEMINI_ERROR = "quota_exceeded"
            elif status_code in {400, 401, 403}:
                LAST_GEMINI_ERROR = "api_key_or_request_error"
            else:
                LAST_GEMINI_ERROR = f"http_{status_code}"
        elif isinstance(exc, requests.exceptions.Timeout):
            LAST_GEMINI_ERROR = "timeout"
        elif isinstance(exc, requests.exceptions.RequestException):
            LAST_GEMINI_ERROR = "network_error"
        else:
            LAST_GEMINI_ERROR = "unavailable"
            
        print(f"ERROR: Gemini API unavailable ({LAST_GEMINI_ERROR}). Using fallback classifier.")
        return _fallback_classify(text)
