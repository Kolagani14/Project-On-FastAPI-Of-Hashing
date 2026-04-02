# FastAPI Password Hashing API

This project is a backend application built using **FastAPI** that demonstrates how to securely handle user passwords using **hashing techniques** instead of storing plain text passwords.
It focuses on implementing authentication basics with secure password storage, which is a critical requirement in any real-world application.
---

## 🚀 Overview

This project shows how to:
* Hash passwords before storing them in a database
* Verify hashed passwords during login
* Build secure REST APIs for user registration and authentication
If you're storing plain passwords anywhere, you're doing it wrong. This project fixes that.
---

## ⚙️ Features
* User registration with hashed password storage
* User login with password verification
* Secure password handling using hashing algorithms
* RESTful API design
* Automatic API documentation (`/docs`)
* Clean and modular code structure
---

## 🛠️ Tech Stack
* **Backend**: FastAPI
* **Language**: Python
* **Hashing Library**: Passlib / bcrypt
* **Validation**: Pydantic
* **Server**: Uvicorn
* **Database (optional)**: SQLite
---

## 🔐 How Hashing Works

Instead of storing:

```
password = "mypassword123"
```

You store:

```
hashed_password = "$2b$12$XyZ..."
```

During login:

* Input password is hashed again
* Compared with stored hash

If it matches → user is authenticated

---

## ▶️ How to Run

1. Run server:

   ```
   uvicorn main:app --reload
   ```
2. Open API docs:

   ```
   http://127.0.0.1:8000/docs
   ```

---

## 🧠 What This Project Teaches

Most beginners make critical security mistakes:

### ❌ Example 1: Storing plain passwords

```python
password = "user123"
```

👉 Anyone accessing DB can see all passwords

---

### ❌ Example 2: Using weak hashing (like md5)

```python
hashlib.md5(password.encode())
```

👉 Easily cracked

---

### ✅ Correct approach (this project)

* Use strong hashing (bcrypt)
* Never store raw passwords
* Verify using secure comparison

---

## 📈 Future Improvements

* Add JWT authentication (access & refresh tokens)
* Implement role-based access control
* Add password reset functionality
* Use PostgreSQL for production
* Add rate limiting for login attempts
---

## 📎 Conclusion
This project demonstrates how to securely handle user authentication using password hashing in FastAPI. It provides a strong foundation for building secure backend systems and avoiding common beginner security mistakes.
