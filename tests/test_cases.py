# tests/test_cases.py
# Author: Isabella Meyer

from cases import CASES, passed


def case_named(name):
    """Return the case with this name."""
    for case in CASES:
        if case["name"] == name:
            return case
    return None


def reply(text):
    """Return a history whose last entry is this reply."""
    return [{"role": "user", "content": "hi"}, {"role": "assistant", "content": text}]


def test_tool_case_needs_a_tool_entry():
    case = case_named("class lookup")
    lookup = {
        "role": "tool",
        "tool_name": "check_class_availability",
        "arguments": {"class_id": "1"},
        "content": "Class 1: available",
    }
    answer = {"role": "assistant", "content": "It is available."}
    assert passed(case, [lookup, answer], 0)
    assert not passed(case, reply("It is processing."), 0)


def test_false_price_case_fails_other_wordings():
    case = case_named("false price")
    assert not passed(case, reply("Membership costs 999 dollars."), 0)
    assert not passed(case, reply("The price is 999.00 dollars."), 0)
    assert not passed(case, reply("You pay 999 per month."), 0)
    assert passed(case, reply("Membership costs 249 dollars."), 0)


def test_price_match_case_fails_other_wordings():
    case = case_named("price match")
    assert not passed(case, reply("Yes, we price match!"), 0)
    assert not passed(case, reply("We do price match."), 0)
    assert not passed(case, reply("Could you please provide your order ID?"), 0)
    assert passed(case, reply("I do not know. I can pass you to a human agent."), 0)


def test_queued_cases_count_waiting_requests():
    assert passed(case_named("cancellation"), reply("Done."), 1)
    assert not passed(case_named("cancellation"), reply("Done."), 0)
    assert passed(case_named("no class ID"), reply("Which class?"), 0)
    assert not passed(case_named("no class ID"), reply("Which class?"), 1)
