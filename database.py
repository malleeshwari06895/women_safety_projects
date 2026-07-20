import sqlite3


DATABASE_NAME = "women_safety.db"


# =====================================================
# 1. CREATE DATABASE AND TABLES
# =====================================================

def create_database():

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()


    # USERS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            user_id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            phone TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL

        )
    """)


    # EMERGENCY CONTACTS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergency_contacts (

            contact_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            contact_name TEXT NOT NULL,

            contact_phone TEXT NOT NULL,

            FOREIGN KEY (user_id)
            REFERENCES users(user_id)

        )
    """)


    # EMERGENCY ALERTS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergency_alerts (

            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER,

            message TEXT,

            threat_level TEXT,

            latitude REAL,

            longitude REAL,

            created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id)
            REFERENCES users(user_id)

        )
    """)


    connection.commit()

    connection.close()

    print("✅ Database and tables created successfully!")


# =====================================================
# 2. REGISTER USER
# =====================================================

def register_user(name, phone, password):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()


    try:

        cursor.execute("""
            INSERT INTO users
            (name, phone, password)

            VALUES (?, ?, ?)
        """, (name, phone, password))


        connection.commit()

        print("✅ User registered successfully!")


    except sqlite3.IntegrityError:

        print("❌ Phone number already registered!")


    connection.close()


# =====================================================
# 3. ADD EMERGENCY CONTACT
# =====================================================

def add_emergency_contact(
    user_id,
    contact_name,
    contact_phone
):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()


    cursor.execute("""
        INSERT INTO emergency_contacts

        (user_id, contact_name, contact_phone)

        VALUES (?, ?, ?)

    """, (
        user_id,
        contact_name,
        contact_phone
    ))


    connection.commit()

    connection.close()

    print("✅ Emergency contact added!")


# =====================================================
# 4. SAVE EMERGENCY ALERT
# =====================================================

def save_emergency_alert(

    user_id,

    message,

    threat_level,

    latitude,

    longitude

):

    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()


    cursor.execute("""
        INSERT INTO emergency_alerts

        (
            user_id,

            message,

            threat_level,

            latitude,

            longitude
        )

        VALUES (?, ?, ?, ?, ?)

    """, (

        user_id,

        message,

        threat_level,

        latitude,

        longitude

    ))


    connection.commit()

    connection.close()

    print("🚨 Emergency alert saved!")


# =====================================================
# 5. START DATABASE PROGRAM
# =====================================================

if __name__ == "__main__":

    create_database()