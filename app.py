"""Job Tracker: Flask REST API + static frontend."""
from flask import Flask, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException
import service

app = Flask(__name__, static_folder=None)


@app.get("/")
def home():
    return send_from_directory("web", "index.html")


@app.get("/api/jobs")
def list_jobs():
    return jsonify(service.all_jobs())


@app.post("/api/jobs")
def add_job():
    service.add(request.form)
    return jsonify(ok=True), 201


@app.put("/api/jobs/<int:job_id>")
def move_job(job_id):
    return _found(service.move(job_id, request.form.get("status")))


@app.delete("/api/jobs/<int:job_id>")
def delete_job(job_id):
    return _found(service.remove(job_id))


@app.get("/api/stats")
def stats():
    return jsonify(service.stats())


def _found(ok):
    return (jsonify(ok=True), 200) if ok else (jsonify(error="Application not found."), 404)


@app.errorhandler(ValueError)
def bad_input(e):
    return jsonify(error=str(e)), 400


@app.errorhandler(Exception)
def server_error(e):
    if isinstance(e, HTTPException):
        return jsonify(error=e.description), e.code
    app.logger.exception(e)
    return jsonify(error=f"Database problem: {e}"), 500


if __name__ == "__main__":
    app.run(port=5000, debug=True)
