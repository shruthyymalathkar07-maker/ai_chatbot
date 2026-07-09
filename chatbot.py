import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", "", text)
    return text

def chatbot_response(user_input):
    text = clean_text(user_input)

    if any(word in text for word in ["hostel", "stay", "room"]):
        return "Amaam, hostel irukku."
    elif any(word in text for word in ["fees", "fee", "amount"]):
        return "Fees department poruthu maarum."
    elif any(word in text for word in ["college", "location", "address"]):
        return "College Chennai-la irukku."
    elif any(word in text for word in ["admission", "apply", "join"]):
        return "Admissions June-la start aagum."
    else:
        return "Konjam clear-aa sollunga 😄"