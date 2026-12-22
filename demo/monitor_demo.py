"""Simplified offline portfolio simulation; NOT the original n8n implementation."""
from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True)
class Post:
    source: str
    url: str
    text: str
    role: str
    company: str
    location: str
    salary: str = "Not specified"


def process(posts, previously_saved):
    seen = set(previously_saved)
    included = ("business analyst", "system analyst", "erp", "bas", "accountant", "finance", "legal")
    excluded = ("dating", "chat operator", "guaranteed income")
    results = {"saved": [], "excluded": [], "duplicates": [], "simulated_alerts": []}
    for post in posts:
        text = f"{post.role} {post.text}".lower()
        if any(word in text for word in excluded) or not any(word in text for word in included):
            results["excluded"].append(post.url)
            continue
        if post.url in seen:
            results["duplicates"].append(post.url)
            continue
        seen.add(post.url)
        results["saved"].append(asdict(post))
        results["simulated_alerts"].append(
            f"Role: {post.role}\nCompany: {post.company}\nLocation: {post.location}"
            f"\nSalary: {post.salary}\nSource: {post.url}"
        )
    return results

POSTS = [
    Post("demo_channel", "https://example.invalid/job/001", "ERP experience", "Business Analyst", "Example Co.", "Remote"),
    Post("demo_channel", "https://example.invalid/job/002", "Dating chat operator", "Chat operator", "Fictional employer", "Remote"),
    Post("demo_channel", "https://example.invalid/job/003", "Already saved", "Business Analyst", "Example Co.", "Remote"),
]

if __name__ == "__main__":
    print(json.dumps(process(POSTS, {"https://example.invalid/job/003"}), indent=2))
