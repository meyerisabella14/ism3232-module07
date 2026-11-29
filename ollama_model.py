# ollama_model.py
# Author: Isabella Meyer

from ollama import ResponseError, chat

MAX_MESSAGES = 20


class OllamaModel:
    """Connect the assistant to a local AI model."""

    def __init__(self, model_name):
        self.model_name = model_name

    def tool_messages(self, message):
        """Convert a tool result into an Ollama message."""
        return [{"role": "tool", "content": message["content"]}]

    def decide(self, instructions, history, tools):
        """Return a reply or a tool request."""
        messages = [{"role": "system", "content": instructions}]

        for message in history[-MAX_MESSAGES:]:
            if message["role"] == "tool":
                messages = messages + self.tool_messages(message)
            else:
                messages.append(message)

        try:
            response = chat(
                model=self.model_name,
                messages=messages,
                tools=tools,
            )
        except (ConnectionError, ResponseError):
            return None

        if response.message.tool_calls:
            call = response.message.tool_calls[0]
            return {
                "tool": call.function.name,
                "arguments": call.function.arguments,
            }

        return {"text": response.message.content}
