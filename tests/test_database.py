import database


def make_db(tmp_path):
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return db_file


def test_create_tables_twice(tmp_path):
    db_file = make_db(tmp_path)
    database.create_tables(db_file)
    assert len(database.all_classes(db_file)) == 5
    assert len(database.all_memberships(db_file)) == 6


def test_find_class_exact_id(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_class(db_file, 1)["class_name"] == "Reformer Pilates"
    assert database.find_class(db_file, 99) is None


def test_sql_injection_is_just_text(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_class(db_file, "1 OR 1=1") is None


def test_change_request_waits(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, 1, "cancel")
    assert number == 1
    assert database.find_request(db_file, number)["request_status"] == "waiting"


def test_approve_request_once(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, 1, "cancel")
    assert database.approve_request(db_file, number) == "Request 1 approved."
    assert database.find_class(db_file, 1)["available_spots"] == 9
    assert database.approve_request(db_file, number) == "Request 1 is already approved."
    assert database.find_class(db_file, 1)["available_spots"] == 9
    assert database.waiting_requests(db_file) == []


def test_reject_request(tmp_path):
    db_file = make_db(tmp_path)
    number = database.add_change_request(db_file, 1, "cancel")
    assert database.reject_request(db_file, number) == "Request 1 rejected."
    assert database.find_class(db_file, 1)["available_spots"] == 8
    assert database.approve_request(db_file, number) == "Request 1 is already rejected."


def test_class_report(tmp_path):
    db_file = make_db(tmp_path)
    report = database.class_report(db_file)
    assert report == [
        {"class_name": "Infrared Mat Pilates", "total_classes": 2},
        {"class_name": "Reformer Pilates", "total_classes": 3},
    ]


def test_update_available_spots(tmp_path):
    db_file = make_db(tmp_path)
    database.update_available_spots(db_file, 1, 15)
    assert database.find_class(db_file, 1)["available_spots"] == 15


def test_update_leaves_other_classes_unchanged(tmp_path):
    db_file = make_db(tmp_path)
    database.update_available_spots(db_file, 1, 15)
    assert database.find_class(db_file, 2)["available_spots"] == 12
