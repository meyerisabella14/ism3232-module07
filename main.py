# main.py
# Author: Isabella Meyer

from agent import SupportChatbot
from database import (
    all_classes,
    approve_request,
    create_tables,
    reject_request,
    waiting_requests,
)
from keyword_model import KeywordModel
from settings import DB_FILE, INSTRUCTIONS
from tools import PilatesTools

create_tables(DB_FILE)

bot = SupportChatbot("Bella", INSTRUCTIONS, PilatesTools(DB_FILE), KeywordModel())

print("Welcome to the Pilates Studio!")
print("Type a message, or type quit to stop.")

user_message = input("You: ")

while user_message != "quit":
    print(f"{bot.name}: {bot.respond(user_message)}")
    user_message = input("You: ")

print(f"Messages in this conversation: {len(bot.history)}")

print("Staff review")

for request in waiting_requests(DB_FILE):
    number = request["request_id"]
    print(f"Request {number}: Class {request['class_id']} - {request['request_type']}")
    answer = input("Approve? yes or no: ")

    if answer == "yes":
        print(approve_request(DB_FILE, number))
    elif answer == "no":
        print(reject_request(DB_FILE, number))
    else:
        print(f"Request {number} is still waiting.")

for row in all_classes(DB_FILE):
    print(
        row["class_id"],
        row["class_name"],
        row["available_spots"],
        "available spots",
    )
