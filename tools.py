# tools.py
# Author: Isabella Meyer

import database


class PilatesTools:
    """Approved tools for the Pilates studio assistant."""

    def __init__(self, db_file):
        self.db_file = db_file

    def tool_list(self):
        return [
            self.check_class_availability,
            self.view_membership_options,
            self.request_booking_changes,
            self.check_request,
        ]

    def check_class_availability(self, class_id):
        """Check Pilates class availability.

        Args:
            class_id: The class ID or requested class day.
        """
        matches = []
        words = [w.strip("?.!,#") for w in class_id.lower().split()]

        for row in database.all_classes(self.db_file):
            if (
                str(row["class_id"]) in [w.strip("?.!,#") for w in words]
                or row["class_day"].lower() in words
            ):
                matches.append(
                    f"Class {row['class_id']}: {row['class_name']} on "
                    f"{row['class_day']} at {row['class_time']} with "
                    f"{row['instructor']}. "
                    f"{row['available_spots']} available spots."
                )

        if not matches:
            return "No matching class was found."
        return " ".join(matches)

    def view_membership_options(self):
        """View Pilates membership prices and benefits.

        Args:
            None.
        """
        return " ".join(
            f"{row['membership_name']}: ${row['price']:.2f}. {row['benefits']}."
            for row in database.all_memberships(self.db_file)
        )

    def request_booking_changes(self, class_id, request_type):
        """Submit a booking change for staff review.

        Args:
            class_id: The class ID.
            request_type: Cancel or reschedule.
        """
        if database.find_class(self.db_file, class_id) is None:
            return "No class with that ID was found."

        request_type = request_type.lower()
        if request_type not in ("cancel", "reschedule"):
            return "Please specify cancel or reschedule."

        number = database.add_change_request(self.db_file, class_id, request_type)
        return f"Request {number} was sent to staff. Your booking has not changed yet."

    def check_request(self, number):
        """Check the status of a booking change request.

        Args:
            number: The request number.
        """
        try:
            request = database.find_request(self.db_file, int(number))
        except (ValueError, OverflowError):
            return "Please provide a valid request number."

        if request is None:
            return f"There is no request {number}."

        return f"Request {number} is {request['request_status']}."

    def run(self, name, arguments, history):
        """Validate tool requests before running them."""
        if name == "check_class_availability":
            class_id = self.clean(arguments, "class_id")
            if not class_id:
                return "The class ID or day is missing."
            if not self.customer_said(history, class_id):
                return "The customer has not given that class ID or day."
            return self.check_class_availability(class_id)

        if name == "view_membership_options":
            return self.view_membership_options()

        if name == "request_booking_changes":
            class_id = self.clean(arguments, "class_id")
            request_type = self.clean(arguments, "request_type")

            if not class_id or not request_type:
                return "The class ID and request type are both needed."

            if not self.customer_said(history, class_id):
                return "The customer has not given that class ID."

            if not self.customer_said(history, request_type):
                return "The customer has not given that request type."

            return self.request_booking_changes(class_id, request_type)

        if name == "check_request":
            number = self.clean(arguments, "number")
            if not number:
                return "The request number is missing."
            if not self.customer_said(history, number):
                return "The customer has not given that request number."
            return self.check_request(number)

        return f"There is no tool named {name}."

    def clean(self, arguments, key):
        return str(arguments.get(key, "")).strip()

    def words(self, text):
        cleaned = []
        for word in text.lower().split():
            cleaned.append(word.strip("?.!,#"))
        return " " + " ".join(cleaned) + " "

    def customer_said(self, history, text):
        wanted = self.words(text)
        for message in history:
            if message["role"] == "user" and wanted in self.words(message["content"]):
                return True
        return False
