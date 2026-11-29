import database
from agent import SupportChatbot
from fake_model import FakeModel
from tools import PilatesTools


def make_bot(tmp_path, model):
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return SupportChatbot("Bella", "Be friendly.", PilatesTools(db_file), model)


def test_model_lookup_from_database(tmp_path):
    model = FakeModel(
        [
            {
                "tool": "check_class_availability",
                "arguments": {"class_id": "1"},
            },
            {"text": "There are 8 available spots."},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Is class 1 available?")
    assert "8 available spots" in bot.history[1]["content"]


def test_made_up_request_refused(tmp_path):
    model = FakeModel(
        [
            {
                "tool": "request_booking_changes",
                "arguments": {
                    "class_id": "2",
                    "request_type": "cancel",
                },
            },
            {"text": "Please confirm your class ID."},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Please cancel class 1")
    assert database.waiting_requests(bot.tools.db_file) == []
