from flask import Flask, abort, render_template, request, session, jsonify, redirect, url_for
from API import solar_api as solar , events_api as event_api , images_api as img, object_api as objects, wiki 
from objects_list import create_list
import os
from dotenv import load_dotenv
from database import sign_up, log_in, lesson

load_dotenv()

app = Flask(__name__)

# app session key 
app.secret_key = os.getenv("SESSION_KEY")

@app.route("/") 
def home():
    return render_template("base.html")

@app.route("/gallery", methods=["GET","POST"])
def gallery():
    if request.method == "POST":
        return render_template("gallery.html")
    else:  
        if "obj" not in session:
            session["obj"] = ['planet', 0]
            
        category = request.args.get("cat_text", default= session['obj'][0])
        idx = request.args.get("idx", default= session['obj'][1], type=int)
        key = []
        val = []
        img_urls = []
        gallery_list = create_list(category, idx)
        if gallery_list:
            session['obj'] = [category, idx]
            
            for ele in gallery_list:
                key.append(next(iter(ele.keys())))
                val.append(next(iter(ele.values())))
        for url in val:
            img_link = img(url)
            img_urls.append(img_link)
            
        return render_template("gallery.html", lst=zip(key, img_urls))
    
@app.route("/info")
def info():
    obj = request.args.get("alt_text", "").strip()
    image_url = request.args.get("image_url")
    description = wiki(obj)
    if not obj:
        abort(400, description="An object name is required.")
    
    if obj in ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Moon"]:
        solar_data = solar(obj.lower())
        return render_template(
            "info.html",
            solar_data=solar_data,
            description= description,
            object_name=obj,
            image_url=image_url,
        )
        
    else:
        space_data = objects(obj)
        return render_template(
            "info.html",
            space_data=space_data,
            description= description,
            object_name=obj,
            image_url=image_url,
        )
    
@app.route("/events")
def events():
    event = event_api()
    return render_template("events.html", event= event)

@app.route("/map")
def map():
    target = request.args.get("target", "Andromeda").strip() or "Andromeda"
    return render_template("sky_map.html", target=target)

@app.route("/sky_map")
def sky_map():
    target = request.args.get("target", "Andromeda").strip() or "Andromeda"
    space_data = objects(target, include_category=True)
    return jsonify({
        "name": space_data.get("name"),
        "category": space_data.get("category"),
        "ra": space_data.get("Right Ascension"),
        "dec": space_data.get("Declaration"),
        "distance": space_data.get("Distance"),
        "constellation": space_data.get("constellation")
    })

@app.route("/about")
def about():
    page = request.args.get("page")
    
    return render_template("page.html", page=page)

@app.route("/account", methods= ["GET","POST"])
def account():
    page = "main"
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        sign_up(username, email)
        page = "success"

        return render_template("account.html", page= page)
   
    return render_template("account.html", page=page)
        
@app.route("/login", methods= ["GET", "POST"])
def login():
    page = "member"
    session['logged_in'] = False
    if request.method == "POST":
        astro_id = request.form.get("astro_id")
        member = log_in(astro_id)
        if member:
            session['astro_id'] = astro_id
            session['profile'] = member
            session['logged_in'] = True
            return redirect(url_for('home'))
        else:
            page = "error"
            return render_template("account.html", page=page)
    
    return render_template("account.html", page=page)

@app.route("/profile", methods= ["GET","POST"])
def profile():
    return render_template(
        "profile.html",
        member=session.get("profile"),
        astro_id=session.get("astro_id"),
    )
    
@app.route("/log_out")
def log_out():
    session['logged_in'] = False
    [session.pop(key, None) for key in ['profile', 'astro_id']]
    return redirect(url_for('profile'))

@app.route("/academy")
def academy():
    if session.get('logged_in'):
        page = "home"
    else:
        page = "no-profile"

    return render_template("/academy/index.html", page=page)
    
@app.route("/learning", methods=["GET","POST"])
def learning():
    return render_template("/academy/learning.html")

@app.route("/course")
def course():
    course_lesson = lesson()
    return render_template("/academy/lessons.html", lesson = course_lesson)