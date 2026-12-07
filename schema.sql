
-- Pilates Studio Database

CREATE TABLE IF NOT EXISTS classes (
    class_id INTEGER PRIMARY KEY,
    class_name TEXT NOT NULL,
    instructor TEXT NOT NULL,
    class_day TEXT NOT NULL,
    class_time TEXT NOT NULL,
    available_spots INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS memberships (
    membership_id INTEGER PRIMARY KEY,
    membership_name TEXT NOT NULL,
    class_limit INTEGER,
    price REAL NOT NULL,
    benefits TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_id INTEGER NOT NULL,
    request_type TEXT NOT NULL,
    request_status TEXT NOT NULL DEFAULT 'waiting'
);
    
-- Sample Pilates Classes

INSERT OR IGNORE INTO classes VALUES
(1, 'Reformer Pilates', 'Sarah', 'Monday', '9:00 AM', 8),
(2, 'Infrared Mat Pilates', 'Emily', 'Tuesday', '10:00 AM', 12),
(3, 'Reformer Pilates', 'Jessica', 'Wednesday', '5:30 PM', 5),
(4, 'Infrared Mat Pilates', 'Ashley', 'Thursday', '8:00 AM', 10),
(5, 'Reformer Pilates', 'Megan', 'Friday', '9:30 AM', 6);

-- Sample Membership Options
-- NULL class_limit means unlimited classes.
-- Prices are fictional examples.

INSERT OR IGNORE INTO memberships VALUES
(1, '5 Class Pack', 5, 125.00, 'Five classes'),
(2, '10 Class Pack', 10, 230.00, 'Ten classes'),
(3, '4 Classes Monthly', 4, 89.00, 'Four classes per month'),
(4, '8 Classes Monthly', 8, 159.00, 'Eight classes per month'),
(5, '12 Classes Monthly', 12, 209.00, 'Twelve classes per month'),
(6, 'Unlimited Monthly', NULL, 249.00, 'Unlimited monthly classes');

