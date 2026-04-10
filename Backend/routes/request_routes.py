from flask import Blueprint, request, jsonify
from Backend.database import SessionLocal
from Backend.models import PriorAuthorizationRequest
from Backend.ai_model import predict_approval
from Backend.rules import evaluate_rules
from datetime import datetime

request_bp = Blueprint("request_bp", __name__)


# 🔹 Submit Request
@request_bp.route("/submit_request", methods=["POST"])
def submit_request():
    db = SessionLocal()
    data = request.json

    try:
        # Run rules
        rule_decision, reasons = evaluate_rules(data)

        # Run AI
        ai_score = float(predict_approval(
            data["age"],
            data["procedure_code"],
            int(data.get("pre_existing", False))
        ))

        # Save to DB
        new_request = PriorAuthorizationRequest(
            patient_id=data.get("patient_id"),
            provider_id=data.get("provider_id"),
            diagnosis_code=data.get("diagnosis_code"),
            procedure_code=str(data.get("procedure_code")),
            status=rule_decision,
            ai_score=float(ai_score),  # convert np.float64 to native float
            rule_reasons="; ".join(reasons),  # save reasons as semicolon-separated text
            submitted_at=datetime.utcnow()
        )

        db.add(new_request)
        db.commit()
        db.refresh(new_request)

        return jsonify({
            "request_id": new_request.id,
            "status": rule_decision,
            "ai_score": ai_score,
            "rule_reasons": reasons
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        db.close()


# 🔹 Review Request
@request_bp.route("/review_request/<int:request_id>", methods=["GET"])
def review_request(request_id):
    db = SessionLocal()

    try:
        req = db.query(PriorAuthorizationRequest).filter_by(id=request_id).first()

        if not req:
            return jsonify({"error": "Request not found"}), 404

        return jsonify({
            "request_id": req.id,
            "status": req.status,
            "ai_score": req.ai_score,
            "diagnosis_code": req.diagnosis_code,
            "procedure_code": req.procedure_code,
            "submitted_at": req.submitted_at
        })

    finally:
        db.close()


# 🔹 Approve / Reject
@request_bp.route("/decision/<int:request_id>", methods=["POST"])
def decision(request_id):
    db = SessionLocal()
    data = request.json

    try:
        req = db.query(PriorAuthorizationRequest).filter_by(id=request_id).first()

        if not req:
            return jsonify({"error": "Request not found"}), 404

        decision = data.get("decision")  # APPROVE / DENY

        if decision not in ["APPROVE", "DENY"]:
            return jsonify({"error": "Invalid decision"}), 400

        req.status = decision
        req.reviewed_at = datetime.utcnow()

        db.commit()

        return jsonify({
            "message": "Decision updated",
            "request_id": req.id,
            "new_status": req.status
        })
    finally:
        db.close()

@request_bp.route("/all_requests", methods=["GET"])
def all_requests():
    db = SessionLocal()
    try:
        requests = db.query(PriorAuthorizationRequest).all()
        result = []
        for r in requests:
            result.append({
                "id": r.id,
                "status": r.status,
                "ai_score": r.ai_score,
                "diagnosis_code": r.diagnosis_code,
                "procedure_code": r.procedure_code,
                "rule_reasons": r.rule_reasons,
                "submitted_at": r.submitted_at,
                "reviewed_at": r.reviewed_at
            })
        return jsonify(result)

    except Exception as e:
        print("ERROR IN /all_requests:", str(e))  # 👈 ADD THIS
        return jsonify({"error": str(e)}), 500

    finally:
        db.close()