from flask import Flask, render_template
from database.database import create_tables
from app.routes.user_routes import user_bp
app = Flask(__name__)
app.secret_key = "mosvar_mundial_2026"
create_tables()
app.register_blueprint(user_bp)
@app.route("/")
def home():
    return render_template("pages/home.html")
if __name__ == "__main__":
    app.run(debug=True)
    