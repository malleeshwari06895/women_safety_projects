import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------------
# 1. TRAINING DATA
# -----------------------------------

data = {
    "walking_speed": [
        1, 1.2, 1.5, 1.8, 2.0,
        3.5, 4.0, 4.5, 5.0,
        6.0, 6.5, 7.0, 7.5
    ],

    "sudden_running": [
        0, 0, 0, 0, 0,
        1, 1, 1, 1,
        1, 1, 1, 1
    ],

    "phone_dropped": [
        0, 0, 0, 0, 0,
        0, 1, 0, 1,
        1, 1, 1, 1
    ],

    "sudden_movement": [
        0, 0, 0, 0, 0,
        1, 1, 1, 1,
        1, 1, 1, 1
    ],

    "user_responded": [
        1, 1, 1, 1, 1,
        1, 1, 0, 0,
        0, 0, 0, 0
    ],

    "voice_emergency": [
        0, 0, 0, 0, 0,
        0, 0, 1, 0,
        1, 1, 1, 1
    ],

    "threat_level": [
        "SAFE", "SAFE", "SAFE", "SAFE", "SAFE",
        "WARNING", "WARNING", "DANGER", "WARNING",
        "DANGER", "DANGER", "DANGER", "DANGER"
    ]
}

df = pd.DataFrame(data)

# -----------------------------------
# 2. INPUT FEATURES
# -----------------------------------

X = df[
    [
        "walking_speed",
        "sudden_running",
        "phone_dropped",
        "sudden_movement",
        "user_responded",
        "voice_emergency"
    ]
]

# Target
y = df["threat_level"]

# -----------------------------------
# 3. SPLIT DATA
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# -----------------------------------
# 4. TRAIN AI/ML MODEL
# -----------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------------
# 5. TEST MODEL ACCURACY
# -----------------------------------

y_prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, y_prediction)

print("\nAI MODEL ACCURACY:", round(accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    y_prediction,
    zero_division=0
))

# -----------------------------------
# 6. GET REAL-TIME USER INPUT
# -----------------------------------

print("\n-----------------------------------")
print("SMART WOMEN SAFETY SYSTEM")
print("-----------------------------------")

walking_speed = float(
    input("Enter walking/running speed: ")
)

sudden_running = int(
    input("Sudden running? (1 = Yes, 0 = No): ")
)

phone_dropped = int(
    input("Phone dropped? (1 = Yes, 0 = No): ")
)

sudden_movement = int(
    input("Sudden movement detected? (1 = Yes, 0 = No): ")
)

user_responded = int(
    input("Did user respond to safety question? (1 = Yes, 0 = No): ")
)

voice_emergency = int(
    input("Emergency voice command detected? (1 = Yes, 0 = No): ")
)

# -----------------------------------
# 7. PREDICT THREAT
# -----------------------------------

user_data = pd.DataFrame(
    [[
        walking_speed,
        sudden_running,
        phone_dropped,
        sudden_movement,
        user_responded,
        voice_emergency
    ]],
    columns=X.columns
)

prediction = model.predict(user_data)[0]

# Probability
probability = model.predict_proba(user_data)[0]

confidence = max(probability) * 100

# -----------------------------------
# 8. DISPLAY RESULT
# -----------------------------------

print("\n-----------------------------------")
print("AI THREAT DETECTION RESULT")
print("-----------------------------------")

print("Threat Level:", prediction)
print("AI Confidence:", round(confidence, 2), "%")

if prediction == "SAFE":

    print("\n✅ User appears to be SAFE.")
    print("No emergency action required.")

elif prediction == "WARNING":

    print("\n⚠️ WARNING DETECTED!")
    print("System asks: Are you safe?")

    if user_responded == 0:

        print("\n🚨 User did not respond!")
        print("Emergency alert should be sent.")

elif prediction == "DANGER":

    print("\n🚨 HIGH DANGER DETECTED!")
    print("Emergency mode activated.")
    print("📍 Share current location")
    print("📞 Contact trusted contacts")
    print("🚔 Contact emergency services")
    print("🗺️ Find safer nearby location")