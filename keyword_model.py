# keyword_model.py
# Author: Isabella Meyer


class KeywordModel:
    """A keyword-based model that works without Ollama."""

    def decide(self, instructions, history, tools):
        last = history[-1]

        if last["role"] == "tool":
            return {"text": last["content"]}

        text = last["content"].lower()

        if "membership" in text or "class pack" in text:
            return {
                "tool": "view_membership_options",
                "arguments": {},
            }

        if "class" in text or "schedule" in text:
            return {
                "tool": "check_class_availability",
                "arguments": {"class_id": last["content"]},
            }

        if "hello" in text or "hi" == text:
            return {"text": "Hello! How can I help you with Pilates today?"}

        return {
            "text": "I can help you check class availability or membership options."
        }
