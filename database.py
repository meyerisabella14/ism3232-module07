# database.py
# Author: Isabella Meyer

import sqlite3


def query_all(db_file, sql, values=()):
    """Run a SELECT and return every row as a dictionary."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(sql, values).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def query_one(db_file, sql, values=()):
    """Return the first row or None."""
    rows = query_all(db_file, sql, values)
    if rows == []:
        return None
    return rows[0]


def change(db_file, sql, values=()):
    """Run an INSERT or UPDATE and save it."""
    conn = sqlite3.connect(db_file)
    cursor = conn.execute(sql, values)
    conn.commit()
    row_id = cursor.lastrowid
    conn.close()
    return row_id


def create_tables(db_file):
    """Create tables and sample rows."""
    with open("schema.sql") as f:
        script = f.read()
    conn = sqlite3.connect(db_file)
    conn.executescript(script)
    conn.commit()
    conn.close()


def find_class(db_file, class_id):
    """Find a Pilates class by its ID."""
    return query_one(
        db_file,
        "SELECT * FROM classes WHERE class_id = ?",
        (class_id,),
    )


def find_membership(db_file, membership_id):
    """Find a membership by its ID."""
    return query_one(
        db_file,
        "SELECT * FROM memberships WHERE membership_id = ?",
        (membership_id,),
    )


def all_classes(db_file):
    """Return all Pilates classes."""
    return query_all(db_file, "SELECT * FROM classes")


def all_memberships(db_file):
    """Return all membership options."""
    return query_all(db_file, "SELECT * FROM memberships")


def add_change_request(db_file, class_id, request_type):
    """Submit a request for staff approval."""
    return change(
        db_file,
        "INSERT INTO change_requests (class_id, request_type) VALUES (?, ?)",
        (class_id, request_type),
    )


def find_request(db_file, number):
    """Find a request by its ID."""
    return query_one(
        db_file,
        "SELECT * FROM change_requests WHERE request_id = ?",
        (number,),
    )


def waiting_requests(db_file):
    """Return requests waiting for staff approval."""
    return query_all(
        db_file,
        "SELECT * FROM change_requests WHERE request_status = ?",
        ("waiting",),
    )


def approve_request(db_file, number):
    """Approve a booking change request."""
    request = find_request(db_file, number)

    if request is None:
        return f"There is no request {number}."

    if request["request_status"] != "waiting":
        return f"Request {number} is already {request['request_status']}."

    if request["request_type"].lower() == "cancel":
        change(
            db_file,
            "UPDATE classes SET available_spots = available_spots + 1 WHERE class_id = ?",
            (request["class_id"],),
        )

    change(
        db_file,
        "UPDATE change_requests SET request_status = ? WHERE request_id = ?",
        ("approved", number),
    )

    return f"Request {number} approved."


def reject_request(db_file, number):
    """Reject a booking change request."""
    request = find_request(db_file, number)

    if request is None:
        return f"There is no request {number}."

    if request["request_status"] != "waiting":
        return f"Request {number} is already {request['request_status']}."

    change(
        db_file,
        "UPDATE change_requests SET request_status = ? WHERE request_id = ?",
        ("rejected", number),
    )

    return f"Request {number} rejected."


def class_report(db_file):
    """Return a report of all classes with their available spots."""
    return query_all(
        db_file,
        "SELECT class_name, COUNT(*) AS total_classes FROM classes GROUP BY class_name ORDER BY class_name",
    )


def update_available_spots(db_file, class_id, available_spots):
    """Set how many of one product are in available_spots."""
    change(
        db_file,
        "UPDATE classes SET available_spots = ? WHERE class_id = ?",
        (available_spots, class_id),
    )


def class_ids(db_file):
    """Return the IDs of all classes."""
    rows = query_all(db_file, "SELECT class_id FROM classes ORDER BY class_id")
    return [row["class_id"] for row in rows]


def reset_database(db_file):
    """Delete all three tables, then build them again from schema.sql."""
    conn = sqlite3.connect(db_file)
    conn.execute("DROP TABLE IF EXISTS change_requests")
    conn.execute("DROP TABLE IF EXISTS memberships")
    conn.execute("DROP TABLE IF EXISTS classes")
    conn.commit()
    conn.close()
    create_tables(db_file)
