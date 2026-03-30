# logger_utils.py
# helper functions for logging

from datetime import datetime


def get_timestamp():
    now = datetime.now()
    milliseconds = str(now.microsecond // 1000).zfill(3)
    formatted = now.strftime("%Y-%m-%d %H:%M:%S")
    return "[" + formatted + "," + milliseconds + "]"


def format_key(character):
    if character == " ":
        return "Key.space"

    elif character.isalpha():
        if character.isupper():
            return ["Key.shift", "'" + character.lower() + "'"]
        else:
            return "'" + character + "'"

    elif character.isdigit():
        return "'" + character + "'"

    else:
        return "SpecialKey(" + character + ")"