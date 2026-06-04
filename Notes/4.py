def send_message(message, urgent=False):
    if urgent:
        print(f"🚨 URGENT: {message}")
    else:
        print(f"Message: {message}")

send_message("Meeting at 3pm")           # normal
send_message("Server is down!", True)    # urgent