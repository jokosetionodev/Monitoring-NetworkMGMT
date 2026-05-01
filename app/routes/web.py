from flask import Blueprint, render_template, request, redirect, url_for
from app.models.target import Target
from app.extensions import db

web = Blueprint("web", __name__)

# 🔥 helper clean URL
def clean_url(url):
    if not url:
        return ""
    url = url.strip()
    url = url.replace(" ", "")
    return url


@web.route("/")
def index():
    targets = Target.query.all()
    return render_template("index.html", targets=targets)


@web.route("/add", methods=["POST"])
def add():
    name = request.form.get("name")
    url = clean_url(request.form.get("url"))

    if not url:
        return "URL tidak boleh kosong", 400

    if not url.startswith("http"):
        url = "http://" + url

    new_target = Target(name=name, url=url, status=True)

    db.session.add(new_target)
    db.session.commit()

    return redirect(url_for("web.index"))


# 🔥 DELETE FEATURE
@web.route("/delete/<int:id>")
def delete(id):
    target = Target.query.get_or_404(id)

    db.session.delete(target)
    db.session.commit()

    return redirect(url_for("web.index"))