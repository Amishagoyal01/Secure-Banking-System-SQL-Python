# 🏦 BANK MANAGEMENT SYSTEM (Python + MySQL)

---

## 🎯 OBJECTIVE
The objective of this project is to design and implement a secure, console-based
Bank Management System using Python and MySQL that follows real-world banking
and accounting principles such as authentication, account control, and
transaction-based ledger recording.

---

## 🛠️ TECHNOLOGY USED
- 🐍 Python
- 🗄️ MySQL
- 🔌 pymysql (Database Connector)
- 🔐 hashlib (SHA-256 hashing)
- 💰 DECIMAL(15,2) for monetary precision

---

## ✨ FEATURES
- 👤 User Signup & Login
- 🔑 Password hashing (no plaintext passwords)
- 🏦 Open bank account (one account per user)
- 🔐 PIN-based security for transactions
- ➕ Deposit money
- ➖ Withdraw money
- 💳 Balance enquiry
- 📜 Transaction history (ledger system)
- 🔗 Foreign key relationships for data integrity

---

## 🗄️ COMPLETE DATABASE SCHEMA (ALL TABLES – ONE PLACE)

```sql
-- ================= DATABASE =================
CREATE DATABASE IF NOT EXISTS Bank_Management_System;
USE Bank_Management_System;

-- ================= USERS TABLE =================
CREATE TABLE IF NOT EXISTS users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255)
);

-- ================= ACCOUNTS TABLE =================
CREATE TABLE IF NOT EXISTS accounts (
    accountno INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50),
    PIN VARCHAR(255),
    balance DECIMAL(15,2),
    FOREIGN KEY (username) REFERENCES users(username)
);

-- ================= TRANSACTIONS TABLE =================
CREATE TABLE IF NOT EXISTS transactions (
    txn_id INT PRIMARY KEY AUTO_INCREMENT,
    accountno INT,
    txn_type VARCHAR(10),
    amount DECIMAL(15,2),
    txn_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (accountno) REFERENCES accounts(accountno)
);
