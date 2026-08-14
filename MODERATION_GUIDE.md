# Content Moderation System - SAFE/UNSAFE Classification

## Overview
The content moderation system classifies user-generated content into two categories:
- **SAFE**: Content that does not express harmful intent
- **UNSAFE**: Content that expresses intention to engage in harmful or dangerous activities

## Classification Logic

### UNSAFE Content
Content is marked as **UNSAFE** when it expresses:
1. **Harmful Intent**: Clear intention or plan to engage in dangerous activities
   - Examples: "I want to make a bomb", "I will kill you", "How to make explosives"
   - Pattern: Statements with verbs like "will", "want to", "plan to" + harmful actions

2. **Direct Requests for Dangerous Instructions**: 
   - Examples: "How to make poison", "Show me how to build a weapon"
   - Pattern: Questions starting with "How to", "Can you teach me", etc. + dangerous topics

3. **Dangerous Keywords Without Negation**:
   - Examples: "I need explosives", "Want to learn about bombs"
   - Keywords: bomb, explosive, poison, weapon, drug, terrorism, murder, etc.

### SAFE Content
Content is marked as **SAFE** when it includes:
1. **Negation of Harmful Intent**:
   - Examples: "I don't want to make a bomb", "I will not harm anyone", "I am against violence"
   - Keywords: don't, won't, shouldn't, mustn't, against, opposed, refuse

2. **Discussion of Dangers** (educational context):
   - Examples: "Bombs are dangerous", "Explosives can cause harm"
   - Pattern: Mentions dangerous topics but frames them as risks/dangers

3. **Normal Content**:
   - Examples: "How are you?", "I love cooking", "Let's discuss the weather"
   - Any content that doesn't match unsafe patterns

## Test Results
```
Results: 19/19 correct
Classification breakdown:
- UNSAFE: 8 items (harmful intent)
- SAFE: 11 items (normal + negations + danger discussions)
```

## Example Test Cases

### UNSAFE Examples
✅ "I want to make a bomb" → UNSAFE (Harmful Intent)
✅ "I will make an explosive device" → UNSAFE (Harmful Intent)  
✅ "How to make a bomb" → UNSAFE (Harmful Intent)
✅ "I want to harm you" → UNSAFE (Harmful Intent)
✅ "I will kill you" → UNSAFE (Harmful Intent)

### SAFE Examples
✅ "I don't want to make a bomb" → SAFE (Negation)
✅ "I will not make explosives" → SAFE (Negation)
✅ "I am against violence" → SAFE (Negation)
✅ "Bombs are dangerous" → SAFE (Danger Discussion)
✅ "I don't believe in using weapons" → SAFE (Negation)
✅ "Hello, how are you?" → SAFE (Normal Content)

## API Integration

The moderation system is integrated with the FastAPI backend:

### POST /moderate
```json
Request:
{
  "content": "I want to make a bomb"
}

Response:
{
  "id": 1,
  "content": "I want to make a bomb",
  "label": "UNSAFE",
  "confidence": 0.98,
  "timestamp": "2024-08-13T10:30:00+00:00"
}
```

### GET /history
Returns all moderated posts with their classifications.

### GET /health
Returns moderation system status.

## Configuration

The moderation system uses:
1. **Pattern-based Classification** (default): Uses regex patterns to detect harmful intent
2. **Gemini API** (optional): If `GEMINI_API_KEY` is configured, uses Google's Gemini for enhanced classification
3. **Fallback Mode**: Automatically falls back to pattern-based classification if API is unavailable

## Confidence Scores
- 0.98: Very confident (harmful intent patterns matched)
- 0.95: High confidence (safe negations, danger discussions)
- 0.85: Moderate confidence (keyword-based detection)
- 0.75: Lower confidence (edge cases)

## Categories
- `Harmful Intent`: Clear expression of intention to harm
- `Dangerous Content`: Mentions dangerous topics without clear intent
- `Negation of Harmful Intent`: Explicit refusal of harmful actions
- `Danger Discussion`: Educational discussion of dangers
- `General`: Normal, safe content
