import database
from tools import PilatesTools


def make_tools(tmp_path):
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return PilatesTools(db_file)


def customer(text):
    return [{"role": "user", "content": text}]


def test_class_lookup(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "check_class_availability",
        {"class_id": "What classes are available Monday?"},
        customer("What classes are available Monday?"),
    )
    assert "Reformer Pilates" in reply
    assert "8 available spots" in reply


def test_membership_options(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "view_membership_options",
        {},
        customer("What memberships do you offer?"),
    )
    assert "Unlimited Monthly" in reply
    assert "$249.00" in reply


def test_booking_change_waits(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_booking_changes",
        {"class_id": "1", "request_type": "cancel"},
        customer("Please cancel class 1"),
    )
    assert "sent to staff" in reply
    assert len(database.waiting_requests(tools.db_file)) == 1
    assert database.find_class(tools.db_file, 1)["available_spots"] == 8


def test_unknown_tool_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("unknown_tool", {}, customer("Hello"))
    assert "There is no tool named" in reply


def test_missing_value_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "check_class_availability",
        {},
        customer("Check my class"),
    )
    assert "missing" in reply


def test_made_up_class_id_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run(
        "request_booking_changes",
        {"class_id": "2", "request_type": "cancel"},
        customer("Please cancel class 1"),
    )
    assert "has not given that class ID" in reply
    assert database.waiting_requests(tools.db_file) == []
