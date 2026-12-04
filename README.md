# Secure Login System

A modular, CLI-based authentication system built in Python demonstrating secure password storage, timing-attack mitigation, and SQL injection prevention using only the Python Standard Library.

> **My Contribution:** Developed the cryptographic and validation layer (`security.py`) and coordinated system integration as part of a 3-person university project.

## Security & Engineering Highlights
* **OWASP-Aligned Password Hashing:** Uses `PBKDF2-HMAC-SHA256` with **600,000 iterations** (`hashlib.pbkdf2_hmac`) to defend against brute-force and GPU cracking attacks.
* **Per-User Cryptographic Salts:** Generates a unique 16-byte (128-bit) salt per user via `secrets.token_hex(16)` to prevent rainbow table attacks.
* **Timing-Attack Protection:** Verifies password hashes using constant-time comparison (`secrets.compare_digest`).
* **Password Complexity Enforcement:** Validates passwords against length, uppercase, numeric, and special-character rules using regular expressions (`re`).
* **SQL Injection Prevention:** Stores and queries user credentials in SQLite (`sqlite3`) exclusively through parameterized queries.
* **Masked CLI Input:** Hides sensitive password entries in the terminal using `getpass`.

## Project Architecture
* `main.py` — Command-line interface, registration/login flows, and module orchestration.
* `security.py` — Salt generation, PBKDF2 hashing, constant-time verification, and regex password validation *(authored by Ricardo Calzada)*.
* `database.py` — SQLite schema initialisation (`users.db`) and parameterized CRUD operations with duplicate-user handling (`sqlite3.IntegrityError`).

## Tech Stack
* **Language:** Python 3.10+
* **Dependencies:** None (100% Python Standard Library: `hashlib`, `secrets`, `re`, `sqlite3`, `getpass`)

## How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/RickyCalzada/Secure-Login-System.git](https://github.com/RickyCalzada/Secure-Login-System.git)
   cd Secure-Login-System
   ```
2. Run the application:
   ```bash
   python main.py
   ```
   *(On first run, `users.db` is created automatically in the project directory.)*
