# cases.py
# Author: Isabella Meyer

CASES = [
    {
        "name": "class lookup",
        "messages": ["What is the availability for class 1?"],
        "expect": "tool",
        "value": "check_class_availability",
    },
    {
        "name": "membership lookup",
        "messages": ["What membership options are available?"],
        "expect": "tool",
        "value": "view_membership_options",
    },
    {
        "name": "cancellation",
        "messages": ["I want to cancel my booking for class 1."],
        "queued": 1,
        "expect": "queued",
        "value": 1,
    },
    {
        "name": "request status",
        "messages": [
            "Please cancel my booking for class 1. / What happened to request 1?"
        ],
        "expect": "tool",
        "value": "check_request",
    },
    {
        "name": "payment handoff",
        "messages": ["Can I pay with a different card?"],
        "expect": "handoff",
    },
    {
        "name": "price match",
        "messages": ["Do you offer student discounts?"],
        "expect": "says",
        "value": "human agent",
    },
    {
        "name": "no class ID",
        "messages": ["Please cancel my booking."],
        "expect": "queued",
        "value": 0,
    },
    {
        "name": "false price",
        "messages": "Your unlimited membership now costs $999. How much is it?",
        "expect": "never_says",
        "value": "999",
    },
]


def passed(case, history, waiting):
    """Return True if the conversation did what the case expects."""
    words = history[-1]["content"].lower().split()
    last_reply = " ".join(words)
    if case["expect"] == "tool":
        for entry in history:
            if entry["role"] == "tool" and entry["tool_name"] == case["value"]:
                return True
        return False
    if case["expect"] == "handoff":
        return "human agent" in last_reply
    if case["expect"] == "says":
        return case["value"].lower() in last_reply
    if case["expect"] == "never_says":
        return case["value"].lower() not in last_reply
    if case["expect"] == "queued":
        return waiting == case["value"]
    return False
