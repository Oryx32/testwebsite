from flask import Blueprint, render_template, redirect, url_for, flash
from .extension import db
from .model import Post
from .form import PostForm

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template("index.html", posts=posts)


@bp.route("/post/new", methods=["GET", "POST"])
def new_post():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(name=form.name.data, title=form.title.data, body=form.body.data)
        db.session.add(post)
        db.session.commit()
        flash("Post created.", "success")
        return redirect(url_for("main.index"))
    return render_template("post_form.html", form=form)
