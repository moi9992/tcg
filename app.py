import os

from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for

from tcg import ajouter_a_collection, collection, ouvrir_paquet, toutes_les_cartes

load_dotenv()
app = Flask(__name__)
app.secret_key = os.environ["SECRET_KEY"]


@app.route("/TCG")
def page_tcg():
    return render_template(
        "tcg.html", collection=collection, toutes_les_cartes=toutes_les_cartes()
    )


@app.route("/", methods=["GET", "POST"])
@app.route("/ouverture", methods=["GET", "POST"])
def page_ouverture():
    paquet = session.get("paquet", None)
    if request.method == "POST" and request.form.get("action") == "ouvrir":
        paquet = ouvrir_paquet()
        ajouter_a_collection(paquet)
        session["paquet"] = paquet
        return redirect(url_for("page_ouverture"))
    return render_template("ouverture.html", paquet=paquet)
