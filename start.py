from voice_detection import listen_to_user
from nlp_emergency_detection import detect_emergency


print("----------------------------------")
print("     SMART WOMEN SAFETY SYSTEM")
print("----------------------------------")

print("\n🎤 Speak your message...")
print("Example: I am in danger, please help me")

# Listen to the user's voice
user_message = listen_to_user()

# Check if voice was converted into text
if user_message:

    print("\n📝 Your message:")
    print(user_message)

    # Detect emergency from the message
    result = detect_emergency(user_message)

    if result == "EMERGENCY":

        print("\n🚨 EMERGENCY DETECTED!")
        print("Emergency response will be activated.")

    else:

        print("\n✅ No emergency detected.")

else:

    print("\n❌ No message was detected.")