from collections import Counter

def build_progress_summary(history):
    diagnoses = [x for x in history if "category" in x]
    categories = Counter(x["category"] for x in diagnoses if x["category"] != "NO_ISSUE_DETECTED")
    transfers = [x for x in history if "transfer_passed" in x]
    return {
        "attempts": len(diagnoses),
        "categories": dict(categories),
        "recurring_count": sum(1 for count in categories.values() if count >= 2),
        "transfer_checks": len(transfers),
        "transfer_passed": sum(x["transfer_passed"] for x in transfers),
        "transfer_total": sum(x["transfer_total"] for x in transfers),
    }
