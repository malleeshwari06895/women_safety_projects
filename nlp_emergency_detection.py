def detect_emergency(message):
    message = message.lower()
    emergency_words = [
        "help",
        "danger",
        "unsafe",
        "save me",
        "emergency",
        "attact",
        "scared",
        "following me",
        "someone is following me",
        "i am in danger",
        "i an not safe",
        "call the police",
        "please help me",
    
    ]
    for word in emergency_words:
        if word in message:
            return "EMERGENCY"
        return "SAFE"

    