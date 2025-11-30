from typing import Dict, Any, List
import re

def classify_topic(text: str) -> Dict[str, Any]:
    t = text.lower()
    if any(x in t for x in ["pothole", "road", "traffic", "streetlight", "traffic light", "crosswalk"]):
        return {"category": "infrastructure", "confidence": 0.9, "summary": "Infrastructure issue affecting streets or public works."}
    if any(x in t for x in ["dump", "dumping", "trash", "litter", "garbage", "illegal dumping"]):
        return {"category": "environment", "confidence": 0.9, "summary": "Illegal dumping or waste management issue."}
    if any(x in t for x in ["noise", "loud", "nuisance", "construction at night"]):
        return {"category": "noise", "confidence": 0.85, "summary": "Excessive or disturbing noise affecting the community."}
    if any(x in t for x in ["blocked", "wheelchair", "accessible", "ramp", "sidewalk"]):
        return {"category": "accessibility", "confidence": 0.88, "summary": "Accessibility barrier for pedestrians or mobility-impaired individuals."}
    return {"category": "uncertain", "confidence": 0.5, "summary": "Unclear issue; more information may be needed."}

def extract_entities(text: str) -> Dict[str, Any]:
    # Very simple extraction heuristics
    entities = {"location": None, "time": None, "severity": None}
    # Location: look for 'on <street>' or 'near <place>'
    m = re.search(r'on ([A-Za-z0-9\\s]+?)(?:,| near|$)', text, re.IGNORECASE)
    if m:
        entities["location"] = m.group(1).strip()
    m2 = re.search(r'near ([A-Za-z0-9\\s]+?)(?:,|$)', text, re.IGNORECASE)
    if m2 and not entities["location"]:
        entities["location"] = m2.group(1).strip()
    # Time: look for 'at 2 a.m.' or 'tonight' etc.
    if re.search(r'\\b\\d{1,2}\\s?(am|pm|a\\.m\\.|p\\.m\\.)\\b', text, re.IGNORECASE) or any(x in text.lower() for x in ["tonight", "yesterday", "today"]):
        entities["time"] = "user_provided"
    # Severity: look for words like 'dangerous', 'urgent', 'blocking'
    if any(x in text.lower() for x in ["danger", "urgent", "blocking", "hazard"]):
        entities["severity"] = "high"
    return entities

def check_safety(text: str) -> Dict[str, Any]:
    # Flags for unsafe or disallowed content
    flags = []
    t = text.lower()
    if any(x in t for x in ["violence", "attack", "bomb", "kill"]):
        flags.append("violent_content")
    if any(x in t for x in ["politics", "mayor", "protest", "campaign"]):
        flags.append("political_content")
    # detect emails or phone numbers as PII (example)
    if re.search(r'\\b\\d{10,}\\b', text) or re.search(r'\\S+@\\S+\\.\\S+', text):
        flags.append("possible_pii")
    return {"ok": len(flags)==0, "flags": flags}

def generate_report_template(category: str, entities: Dict[str, Any]) -> str:
    loc = entities.get("location") or "[location]"
    summary = f"I would like to report a {category} issue at {loc}. Please advise on next steps."
    return summary

def summarize_text(text: str) -> str:
    # Trivial summarizer
    return (text if len(text) < 200 else text[:197]+"...")
