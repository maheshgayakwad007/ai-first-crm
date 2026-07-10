from datetime import datetime, timedelta

def get_relative_date(text):

    text = text.lower()

    today = datetime.now()

    if "today" in text:
        return today.strftime("%d-%m-%Y")

    if "yesterday" in text:
        return (today - timedelta(days=1)).strftime("%d-%m-%Y")

    if "tomorrow" in text:
        return (today + timedelta(days=1)).strftime("%d-%m-%Y")

    if "two days before" in text:
        return (today - timedelta(days=2)).strftime("%d-%m-%Y")

    if "after a week" in text:
        return (today + timedelta(days=7)).strftime("%d-%m-%Y")

    return today.strftime("%d-%m-%Y")