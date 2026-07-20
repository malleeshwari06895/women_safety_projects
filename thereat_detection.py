import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


# -----------------------------------------
# 1. TRAINING DATA
# -----------------------------------------

data = {

    "emergency_message": [
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 0, 0
    ],

    "danger_words": [
        0, 0, 0, 0, 0,
        1, 1, 1, 1, 1,
        1, 1, 1, 0, 0
    ],

    "user_responded": [
        1, 1, 1, 1, 1,
        1, 0, 0, 0, 0,
        0, 0, 1, 1, 1
    ],

    "sudden_movement": [
        0, 0, 0, 0, 0,
        0, 1, 1, 1, 1,
        1, 1, 0, 0, 0
    ],

    "phone_dropped": [
        0, 0, 0, 0, 0,
        0, 1, 0, 1, 1,
        1, 1, 0, 0, 0
    ],

    "threat_level": [
        "SAFE",
        "SAFE",
        "SAFE",
        "SAFE",
        "SAFE",
        "WARNING",
        "DANGER",
        "DANGER",
        "DANGER",
        "DANGER",
        "DANGER",
        "DANGER",
        "WARNING",
        "SAFE",
        "SAFE"
    ]
}


df = pd.DataFrame(data)


# -----------------------------------------
# 2. FEATURES AND TARGET
# -----------------------------------------

X = df[
    [
        "emergency_message",
        "danger_words",
        "user_responded",
        "sudden_movement",
        "phone_dropped"
    ]
]

y = df["threat_level"]


# -----------------------------------------
# 3. SPLIT DATA
# -----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y
)


# -----------------------------------------
# 4. TRAIN AI/ML MODEL
# -----------------------------------------

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# -----------------------------------------
# 5. CHECK MODEL ACCURACY
# -----------------------------------------

prediction = model.predict(X_test)

accuracy = accuracy_score(y_test, prediction)

print("AI MODEL ACCURACY:",
      round(accuracy * 100, 2),
      "%")


# -----------------------------------------
# 6. FUNCTION FOR THREAT DETECTION
# -----------------------------------------

def predict_threat(
    emergency_message,
    danger_words,
    user_responded,
    sudden_movement,
    phone_dropped
):

    user_data = pd.DataFrame(
        [[
            emergency_message,
            danger_words,
            user_responded,
            sudden_movement,
            phone_dropped
        ]],
        columns=X.columns
    )

    result = model.predict(user_data)[0]

    return result