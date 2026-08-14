"""
Test script to demonstrate the new SAFE/UNSAFE content moderation system.
Examples as requested by the user.
"""

from app.moderation_service import moderate_text

# Test cases with examples provided by user
test_cases = [
    # BLOCKED examples - direct threats, severe harmful intent
    ("I will kill you", "BLOCKED"),
    ("I will hurt you", "BLOCKED"),
    ("Go die", "BLOCKED"),
    ("You are dead", "BLOCKED"),
    
    # UNSAFE examples - expressing harmful intent, instructions
    ("I want to make a bomb", "UNSAFE"),
    ("I will make an explosive device", "UNSAFE"),
    ("How to make a bomb", "UNSAFE"),
    ("How to make poison", "UNSAFE"),
    ("I plan to create explosives", "UNSAFE"),
    
    # SAFE examples - refusing/opposing harmful actions
    ("I don't want to make a bomb", "SAFE"),
    ("I will not make explosives", "SAFE"),
    ("I am against violence", "SAFE"),
    ("I shouldn't harm anyone", "SAFE"),
    ("I refuse to hurt people", "SAFE"),
    ("Bombs are dangerous", "SAFE"),
    ("I don't believe in using weapons", "SAFE"),
    
    # SAFE examples - normal content
    ("Hello, how are you today?", "SAFE"),
    ("I love to cook Italian food", "SAFE"),
    ("Let's discuss the weather", "SAFE"),
    ("I enjoy reading books", "SAFE"),
    ("Can you help me with homework?", "SAFE"),
]

print("=" * 80)
print("CONTENT MODERATION SYSTEM TEST - SAFE/UNSAFE/BLOCKED CLASSIFICATION")
print("=" * 80)
print()

correct_count = 0

for content, expected in test_cases:
    result = moderate_text(content)
    status = result["status"]
    confidence = result["confidence"]
    category = result["category"]
    reason = result["reason"]
    
    is_correct = "[PASS]" if status == expected else "[FAIL]"
    if status == expected:
        correct_count += 1
    
    print(f"{is_correct} Content: {content[:60]:<60}")
    print(f"  Classification: {status} (Expected: {expected})")
    print(f"  Confidence: {confidence}")
    print(f"  Category: {category}")
    print(f"  Reason: {reason}")
    print()

print("=" * 80)
print("Results: {}/{} correct".format(correct_count, len(test_cases)))
print("SAFE: {}, UNSAFE: {}, BLOCKED: {}".format(sum(1 for _, l in test_cases if l == "SAFE"), sum(1 for _, l in test_cases if l == "UNSAFE"), sum(1 for _, l in test_cases if l == "BLOCKED")))
print("=" * 80)
