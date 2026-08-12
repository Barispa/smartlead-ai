from flask import Blueprint, jsonify, render_template, request

from .services.ai_service import AIServiceError, ai_service
from .database import lead_ekle, tum_leadler


pages_bp = Blueprint("pages", __name__)
api_bp = Blueprint("api", __name__, url_prefix="/api")


@pages_bp.route("/")
def index():
    return render_template("index.html")


@pages_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@api_bp.route("/sohbet", methods=["POST"])
def sohbet():
    data = request.get_json(silent=True) or {}

    mesaj = data.get("mesaj", "").strip()
    gecmis = data.get("gecmis", [])

    if not mesaj:
        return jsonify({
            "basari": False,
            "hata": "Mesaj alanı zorunludur."
        }), 400

    try:
        yanit = ai_service.yanit_uret(mesaj, gecmis)

        return jsonify({
            "basari": True,
            "yanit": yanit
        }), 200

    except AIServiceError:
        return jsonify({
            "basari": False,
            "hata": "Şu anda yapay zekâ hizmetine ulaşılamıyor. Lütfen daha sonra tekrar deneyin."
        }), 503


@api_bp.route("/leads", methods=["POST"])
def lead_ekle_route():
    data = request.get_json(silent=True) or {}

    isim = data.get("isim", "").strip()
    telefon = data.get("telefon", "").strip()
    mesaj = data.get("mesaj", "").strip()

    if not isim or not telefon:
        return jsonify({
            "basari": False,
            "hata": "İsim ve telefon alanları zorunludur."
        }), 400

    lead_id = lead_ekle(isim, telefon, mesaj)

    return jsonify({
        "basari": True,
        "id": lead_id
    }), 201


@api_bp.route("/leads", methods=["GET"])
def leads_listele():
    leads = tum_leadler()

    return jsonify({
        "basari": True,
        "leadler": [dict(lead) for lead in leads]
    }), 200