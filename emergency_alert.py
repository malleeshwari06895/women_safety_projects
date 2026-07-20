
import sqlite3
from datetime import datetime


# -----------------------------
# DATABASE CONNECTION
# -----------------------------
def connect_database():
    connection = sqlite3.connect("women_safety.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergency_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            threat_level TEXT,
            latitude REAL,
            longitude REAL,
            alert_time TEXT
        )
    """)

    connection.commit()

    return connection


# -----------------------------
# SEND EMERGENCY ALERT
# -----------------------------
def send_emergency_alert(
    user_id,
    message,
    threat_level,
    latitude,
    longitude
):

    connection = connect_database()
    cursor = connection.cursor()

    alert_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Save alert in database
    cursor.execute("""
        INSERT INTO emergency_alerts
        (user_id, message, threat_level, latitude, longitude, alert_time)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        message,
        threat_level,
        latitude,
        longitude,
        alert_time
    ))

    connection.commit()
    connection.close()

    # Display emergency alert
    print()
    print("🚨 EMERGENCY ALERT SENT!")
    print("--------------------------------")
    print("User ID:", user_id)
    print("Message:", message)
    print("Threat Level:", threat_level)
    print("Latitude:", latitude)
    print("Longitude:", longitude)
    print("Alert Time:", alert_time)
    print("--------------------------------")
    print("Alert saved successfully in the database.")


# -----------------------------
# MAIN PROGRAM
# -----------------------------
if __name__ == "__main__":

    send_emergency_alert(
        user_id=1,
        message="Someone is following me. Please help me.",
        threat_level="DANGER",
        latitude=17.3850,
        longitude=78.4867
    )
