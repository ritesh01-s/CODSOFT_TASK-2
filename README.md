# Cloud Data Deduplication System

A cloud-based file storage application developed as **Task 2 of the CodSoft Internship**. The system detects duplicate files using **SHA-256 hashing** and prevents the same user from storing the same file multiple times while allowing different users to store their own copies.

---

### Task Objective

The objective of this project is to develop a cloud-based application that:

- Detects duplicate data records.
- Validates newly uploaded files against existing records.
- Prevents duplicate files from being stored for the same user.
- Stores only verified and unique files.
- Improves storage efficiency and maintains database consistency.

---

## 🚀 Project Overview

The Cloud Data Deduplication System is built using **Flask and Amazon S3**.

Whenever a user uploads a file, the system calculates a unique **SHA-256 hash** for the file content. The generated hash is compared with the hashes of files already uploaded by the same user.

If the same hash already exists for that user, the system identifies the file as a duplicate and prevents the upload.

If the hash does not exist for that user, the file is considered unique and is uploaded to Amazon S3.

### Deduplication Rule

```text
Same User + Same File Hash
        ↓
Duplicate Detected
        ↓
Upload Rejected

Different User + Same File Hash
        ↓
Allowed
        ↓
File Stored Separately
```
---
### ✨ Features
- User registration and login
- Secure password hashing
- User-specific file management
- File upload to Amazon S3
- SHA-256 file hashing
- User-specific duplicate detection
- Duplicate upload prevention
- Unique S3 object keys
- File size tracking
- File viewing using presigned URLs
- File downloading using presigned URLs
- File deletion
- User-specific My Files section
- Cloud-based storage using Amazon S3
---

### 🔐 How Deduplication Works

The system uses SHA-256 hashing to identify duplicate file content.

# Upload Process
User selects a file
        ↓
File size is calculated
        ↓
SHA-256 hash is generated
        ↓
Current user's ID + file hash are checked
        ↓
     ┌───────────────┐
     │ Hash exists?  │
     └───────┬───────┘
             │
       ┌─────┴─────┐
       ↓           ↓
      Yes          No
       ↓           ↓
Duplicate       Unique
Detected          File
       ↓           ↓
Reject          Generate
Upload          S3 Key
                   ↓
              Upload to S3
                   ↓
             Save database

## 🛠️ Technologies Used

### Backend
- Python
- Flask
- Flask-Login
- Flask-Bcrypt
- SQLAlchemy
- SQLite
- Boto3 (AWS SDK)

### Frontend
- HTML5
- CSS3
- JavaScript
- Font Awesome

### Cloud
- Amazon Web Services (AWS)
- Amazon S3

---

## 📂 Project Structure

```text
Cloud-data-deduplication-system/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── signup.html
│
├── app.py
├── models.py
├── config.py
├── s3_service.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/ritesh01-s/CODSOFT_TASK-1.git
```

Move into the project folder.

```bash
cd Cloud-data-deduplication-system
```

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

Install the required packages.

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure your AWS credentials.

Example:

```env
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY
AWS_BUCKET_NAME=YOUR_BUCKET_NAME
AWS_REGION=YOUR_REGION
```

Run the application.

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📸 Screenshots


---

## 🔒 Security

- Passwords are securely hashed using Flask-Bcrypt.
- Files are stored securely in Amazon S3.
- File viewing is handled using pre-signed URLs.
- User authentication is managed with Flask-Login.
- Users can access only their own uploaded files.

---

## 🎯 Conclusion

The Cloud Data Deduplication System provides a user-specific mechanism for detecting and preventing duplicate file uploads.

By generating a SHA-256 hash for every uploaded file and comparing it against the current user's existing file records, the system ensures that the same user cannot store the same file multiple times.

At the same time, different users can independently store the same file without receiving a duplicate warning.

The integration with Amazon S3 provides reliable cloud storage, while unique user-based S3 keys prevent filename conflicts between users.


## 👨‍💻 Author

**Ritesh Sangannavar**

Master of Computer Applications (MCA)

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.