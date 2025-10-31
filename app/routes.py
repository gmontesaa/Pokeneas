import os, random, socket
from flask import Blueprint, jsonify, render_template
from app.models import POKENEAS
from app.s3 import build_image_url

bp = Blueprint("routes", __name__)

def get_container_id():
    return socket.gethostname()

@bp.get("/api/pokenea")
def api_random_pokenea():
    pokenea = random.choice(POKENEAS)
    return jsonify({
        "id": pokenea["id"],
        "nombre": pokenea["nombre"],
        "altura": pokenea["altura"],
        "habilidad": pokenea["habilidad"],
        "container_id": get_container_id(),
    })

@bp.get("/pokenea")
def view_random_pokenea():
    pokenea = random.choice(POKENEAS)
    return render_template("pokenea.html",
        nombre=pokenea["nombre"],
        frase=pokenea["frase"],
        altura=pokenea.get("altura"),
        habilidad=pokenea.get("habilidad"),
        imagen_url=build_image_url(pokenea["image_key"]),
        container_id=get_container_id()
    )

@bp.get("/")
def index():
    # Redirige a la vista principal para que no dé 404 en "/"
    from flask import redirect, url_for
    return redirect(url_for("routes.view_random_pokenea"))

@bp.get("/healthz")
def healthz():
    return {"status": "ok", "container_id": get_container_id()}, 200
