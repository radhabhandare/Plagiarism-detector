import os, time, json, sys
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user

# local imports
from models import db, User, Report
from text_extraction import extract_text_from_file
from utils_preprocess import clean_text
from rabin_karp import rabin_karp_similarity
from ngram import ngram_jaccard_similarity
from cosine_sim import cosine_similarity_percent
from mcdm import compute_scores
from grammar_check import grammar_report

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))
TEMPLATES_DIR = os.path.join(FRONTEND_DIR, "templates")
STATIC_DIR = os.path.join(FRONTEND_DIR, "static")

app = Flask(__name__, template_folder=TEMPLATES_DIR, static_folder=STATIC_DIR, static_url_path='/static')
app.config['SECRET_KEY'] = "replace_this_with_a_secret_in_production"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'plagiarism.db')
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, "uploads")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)

with app.app_context():
    db.create_all()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method=="POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "danger")
            return redirect(url_for('register'))
        user = User(username=username, email=email,
                    password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash("Registration successful. Please login.", "success")
        return redirect(url_for('login'))
    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = User.query.filter_by(email=email).first()
        if not user or not check_password_hash(user.password_hash, password):
            flash("Invalid credentials", "danger")
            return redirect(url_for('login'))
        login_user(user)
        return redirect(url_for('dashboard'))
    return render_template("login.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out", "info")
    return redirect(url_for('login'))

@app.route("/dashboard")
@login_required
def dashboard():
    recent = Report.query.filter_by(user_id=current_user.id).order_by(Report.created_at.desc()).limit(5).all()
    return render_template("dashboard.html", recent=recent)

@app.route("/upload", methods=["GET","POST"])
@login_required
def upload():
    if request.method == "POST":
        file1 = request.files.get("file1")
        text_input = request.form.get("textinput")

        if not file1 and not text_input:
            flash("Please upload a file or paste text.", "warning")
            return redirect(url_for("upload"))

        if file1:
            fn1 = secure_filename(file1.filename)
            path1 = os.path.join(app.config['UPLOAD_FOLDER'], f"{int(time.time())}_{fn1}")
            file1.save(path1)
            text1 = extract_text_from_file(path1)
        else:
            fn1 = "Typed_Text.txt"
            path1 = None
            text1 = text_input

        clean1 = clean_text(text1)
        reference_text = "This is a sample reference text for plagiarism detection."
        clean2 = clean_text(reference_text)

        # Algorithms
        t0 = time.time()
        sim_rk, matches_rk = rabin_karp_similarity(clean1, clean2, k=5)
        t_rk = time.time() - t0
        mem_rk = sys.getsizeof(clean1) + sys.getsizeof(clean2) + sys.getsizeof(matches_rk)

        t0 = time.time()
        sim_ng, matches_ng = ngram_jaccard_similarity(clean1, clean2, n=3, return_matches=True)
        t_ng = time.time() - t0
        mem_ng = sys.getsizeof(clean1) + sys.getsizeof(clean2) + sys.getsizeof(matches_ng)

        t0 = time.time()
        sim_cs = cosine_similarity_percent(clean1, clean2)
        t_cs = time.time() - t0
        mem_cs = sys.getsizeof(clean1) + sys.getsizeof(clean2)

        scores = compute_scores(
            similarities=[sim_rk, sim_ng, sim_cs],
            times=[t_rk, t_ng, t_cs],
            memories=[mem_rk, mem_ng, mem_cs]
        )

        grammar_results = grammar_report(text1)

        report = Report(
            user_id=current_user.id,
            filename1=fn1,
            filename2="Reference_Text",
            file_path1=path1,
            file_path2=None,
            similarity_rk=sim_rk,
            similarity_ng=sim_ng,
            similarity_cs=sim_cs,
            time_rk=t_rk, time_ng=t_ng, time_cs=t_cs,
            mem_rk=mem_rk, mem_ng=mem_ng, mem_cs=mem_cs,
            score_rk=scores['rabin_karp'],
            score_ng=scores['ngram'],
            score_cs=scores['cosine'],
            details=json.dumps({
                "matches_rk": matches_rk,
                "matches_ng": matches_ng,
                "grammar": grammar_results
            })
        )
        db.session.add(report)
        db.session.commit()

        flash("Analysis complete!", "success")
        return redirect(url_for("view_report", report_id=report.id))

    return render_template("upload.html")

@app.route("/history")
@login_required
def history():
    reports = Report.query.filter_by(user_id=current_user.id).order_by(Report.created_at.desc()).all()
    return render_template("history.html", reports=reports)

@app.route("/report/<int:report_id>")
@login_required
def view_report(report_id):
    report = Report.query.get_or_404(report_id)
    details = {}
    try:
        details = json.loads(report.details or "{}")
    except:
        details = {}
    return render_template("view_report.html", r=report, details=details)

if __name__ == "__main__":
    app.run(debug=True)
