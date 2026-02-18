from flask import Flask, request, jsonify
from supabase import create_client, Client

app = Flask(__name__)

SUPABASE_URL = "https://qkurfwlxbdizwekizecx.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InFrdXJmd2x4YmRpendla2l6ZWN4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzEzNDIxNTQsImV4cCI6MjA4NjkxODE1NH0.qv_8BfipvwKdJHFCHlH3q6ioeZeS8_613vX3kUBvang"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


# ─────────────────────────────────────────────
# DONOR ROUTES
# ─────────────────────────────────────────────

@app.route("/donors", methods=["GET"])
def get_donors():
    """Ambil semua data donor."""
    try:
        response = supabase.table("donors").select("*").execute()
        return jsonify({"status": "success", "data": response.data}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/donors/<int:donor_id>", methods=["GET"])
def get_donor(donor_id):
    """Ambil data donor berdasarkan ID."""
    try:
        response = supabase.table("donors").select("*").eq("id", donor_id).execute()
        if not response.data:
            return jsonify({"status": "error", "message": "Donor tidak ditemukan"}), 404
        return jsonify({"status": "success", "data": response.data[0]}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/donors", methods=["POST"])
def create_donor():
    """Tambah data donor baru."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "error", "message": "Body request tidak boleh kosong"}), 400

        required_fields = ["name", "blood_type", "phone"]
        for field in required_fields:
            if field not in data:
                return jsonify({"status": "error", "message": f"Field '{field}' wajib diisi"}), 400

        response = supabase.table("donors").insert(data).execute()
        return jsonify({"status": "success", "data": response.data}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/donors/<int:donor_id>", methods=["PUT"])
def update_donor(donor_id):
    """Update data donor berdasarkan ID."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "error", "message": "Body request tidak boleh kosong"}), 400

        response = supabase.table("donors").update(data).eq("id", donor_id).execute()
        if not response.data:
            return jsonify({"status": "error", "message": "Donor tidak ditemukan"}), 404
        return jsonify({"status": "success", "data": response.data}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/donors/<int:donor_id>", methods=["DELETE"])
def delete_donor(donor_id):
    """Hapus data donor berdasarkan ID."""
    try:
        response = supabase.table("donors").delete().eq("id", donor_id).execute()
        return jsonify({"status": "success", "message": "Donor berhasil dihapus"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ─────────────────────────────────────────────
# DONATION ROUTES
# ─────────────────────────────────────────────

@app.route("/donations", methods=["GET"])
def get_donations():
    """Ambil semua data donasi."""
    try:
        response = supabase.table("donations").select("*").execute()
        return jsonify({"status": "success", "data": response.data}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/donations", methods=["POST"])
def create_donation():
    """Catat donasi baru."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"status": "error", "message": "Body request tidak boleh kosong"}), 400

        required_fields = ["donor_id", "amount", "donation_date"]
        for field in required_fields:
            if field not in data:
                return jsonify({"status": "error", "message": f"Field '{field}' wajib diisi"}), 400

        response = supabase.table("donations").insert(data).execute()
        return jsonify({"status": "success", "data": response.data}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# ─────────────────────────────────────────────
# HEALTH CHECK
# ─────────────────────────────────────────────

@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "message": "Donor Backend is running"}), 200


if __name__ == "__main__":
    app.run(debug=True)
