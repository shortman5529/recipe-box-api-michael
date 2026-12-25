from app import app, get_db   # import the Flask app and get_db
from auth_utils import hash_password, verify_password

def main():
    with app.app_context():
        db = get_db()

        username = "hash_demo_user"
        plain_password = "TempUser123!"

        # create hash
        password_hash = hash_password(plain_password)
        print("Plain password:", plain_password)
        print("Generated hash:", password_hash)

        # store in DB
        db.execute(
            """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
            ON CONFLICT(username) DO UPDATE SET password_hash = excluded.password_hash;
            """,
            (username, "hash_demo@example.com", password_hash),
        )
        db.commit()

        # read back
        row = db.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()

        stored_hash = row["password_hash"]
        print("Stored hash from DB:", stored_hash)

        print("Right guess check:",
              verify_password(stored_hash, "TempUser123!"))
        print("Wrong guess check:",
              verify_password(stored_hash, "WrongPassword!"))
if __name__ == "__main__":
    main()
    