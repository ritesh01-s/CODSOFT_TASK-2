from flask import Flask, render_template, request, redirect, url_for, flash
import hashlib
import uuid
from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)
from flask_bcrypt import Bcrypt
from config import Config
from models import ( db, User, File )
from s3_service import ( upload_file, generate_view_url, generate_download_url, delete_file )

# Initialize Flask App
app = Flask(__name__)
app.config.from_object(Config)

# Initialize Extensions
db.init_app(app)
bcrypt = Bcrypt(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Create Database Automatically
with app.app_context():
    db.create_all()


# Home Route
@app.route("/")
def home():
    page = request.args.get("page")

    if current_user.is_authenticated:

        files = File.query.filter_by(
            user_id=current_user.id
        ).all()

        total_files = len(files)

        total_storage = sum(file.file_size or 0 for file in files)

        image_extensions = (
            ".png", ".jpg", ".jpeg", ".gif",
            ".bmp", ".webp"
        )

        document_extensions = (
            ".pdf", ".doc", ".docx",
            ".ppt", ".pptx",
            ".xls", ".xlsx",
            ".txt"
        )

        total_images = sum(
            1 for file in files
            if file.filename.lower().endswith(image_extensions)
        )

        total_documents = sum(
            1 for file in files
            if file.filename.lower().endswith(document_extensions)
        )

        return render_template(
            "index.html",
            username=current_user.username,
            files=files,
            total_files=total_files,
            total_storage=total_storage,
            total_images=total_images,
            total_documents=total_documents,
            page=page
        )

    return render_template("index.html", username="Guest")

@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        # Check if email already exists
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered!", "danger")
            return redirect(url_for("signup"))

        # Hash Password
        hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

        # Create User
        user = User(
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()

        flash("Registration Successful! Please Login.", "success")

        return redirect(url_for("login"))

    return render_template("signup.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and bcrypt.check_password_hash(user.password, password):

            login_user(user)

            flash("Login Successful!", "success")

            return redirect(url_for("home"))

        flash("Invalid Email or Password!", "danger")

        return redirect(url_for("login"))

    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():

    return redirect(url_for("home"))

@app.route("/upload", methods=["POST"])
@login_required
def upload():

    if "file" not in request.files:
        flash("No file selected!", "danger")
        return redirect(url_for("dashboard"))

    file = request.files["file"]

    if file.filename == "":
        flash("Please choose a file.", "warning")
        return redirect(url_for("dashboard"))

    # Get file size
    file.seek(0, 2)
    file_size = file.tell()
    file.seek(0)

    # Generate SHA-256 hash
    file_hash = hashlib.sha256(file.read()).hexdigest()

    # Reset file pointer after reading
    file.seek(0)

    # Check duplicate for the current user
    existing_file = File.query.filter_by(
        user_id=current_user.id,
        file_hash=file_hash
    ).first()

    if existing_file:
        flash(
            "Duplicate detected! This file has already been uploaded to your account.",
            "warning"
        )
        return redirect(url_for("home", page="myfiles"))

    # Upload only if the file is unique for this user
    s3_key = f"{current_user.id}/{uuid.uuid4()}_{file.filename}"
    uploaded = upload_file(file, s3_key)

    if uploaded:

        new_file = File(
            filename=file.filename,
            s3_key=s3_key,
            file_size=file_size,
            file_hash=file_hash,
            user_id=current_user.id
        )

        db.session.add(new_file)
        db.session.commit()

        flash("File uploaded successfully!", "success")

    else:
        flash("Upload failed!", "danger")

    return redirect(url_for("home", page="myfiles"))
    
@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("Logged Out Successfully!", "success")

    return redirect(url_for("home"))

@app.route("/view/<int:file_id>")
@login_required
def view_file(file_id):

    file = File.query.filter_by(
        id=file_id,
        user_id=current_user.id
    ).first()

    if not file:

        flash("File not found!", "danger")
        return redirect(url_for("dashboard"))

    url = generate_view_url(file.s3_key)

    return redirect(url)

@app.route("/download/<int:file_id>")
@login_required
def download_file(file_id):

    file = File.query.filter_by(
        id=file_id,
        user_id=current_user.id
    ).first()

    if not file:

        flash("File not found!", "danger")
        return redirect(url_for("dashboard"))

    url = generate_download_url(
        file.s3_key,
        file.filename
    )

    return redirect(url)

@app.route("/delete/<int:file_id>")
@login_required
def delete_uploaded_file(file_id):

    file = File.query.filter_by(
        id=file_id,
        user_id=current_user.id
    ).first()

    if not file:

        flash("File not found!", "danger")
        return redirect(url_for("dashboard"))

    if delete_file(file.s3_key):

        db.session.delete(file)
        db.session.commit()

        flash("File deleted successfully!", "success")

    else:

        flash("Unable to delete file.", "danger")

    return redirect(url_for("home", page="myfiles"))


if __name__ == "__main__":
    app.run(debug=True)